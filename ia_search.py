
import requests
from bs4 import BeautifulSoup
from transformers import pipeline
import sys
import os
from urllib.parse import urlparse, parse_qs

# --- Redirigir stderr a dev/null para suprimir mensajes de advertencia de transformers ---
# Esto es opcional, pero puede limpiar la salida
original_stderr = sys.stderr
sys.stderr = open(os.devnull, 'w')

# --- Configurar proxy Tor ---
proxies = {
    'http': 'socks5h://127.0.0.1:9150',
    'https': 'socks5h://127.0.0.1:9150'
}

# --- Buscar en Ahmia ---
def buscar_ahmia(query, max_links=30):
    # Usamos una URL de un mirror de Ahmia que suele estar activo.
    # Los servicios .onion pueden ser inestables.
    url = f"https://ahmia.fi/search/?q={query}"
    print(f"Buscando '{query}' en Ahmia...")
    try:
        # No usamos proxy para buscar en ahmia.fi, que es de la clearnet
        response = requests.get(url, timeout=15)
        response.raise_for_status() # Lanza un error si la petición falla
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Extraemos los links .onion de los resultados
        results = soup.select('li.result h4 a')
        links = []
        for a in results:
            href = a.get('href')
            if href and 'redirect_url=' in href:
                parsed_href = urlparse(href)
                redirect_url_list = parse_qs(parsed_href.query).get('redirect_url')
                if redirect_url_list:
                    links.append(redirect_url_list[0])

        print(f"Se encontraron {len(links)} enlaces .onion.")
        return links[:max_links]
    except Exception as e:
        print(f"Error al conectar con Ahmia: {e}")
        return []

# --- Leer contenido de los enlaces ---
def leer_links(links):
    textos = []
    print("Intentando leer contenido de los enlaces (puede tardar)...")
    for link in links:
        try:
            print(f"Accediendo a: {link}")
            r = requests.get(link, proxies=proxies, timeout=20)
            r.raise_for_status()
            # Usamos BeautifulSoup para extraer solo el texto visible
            soup = BeautifulSoup(r.content, "html.parser")
            for script in soup(["script", "style"]): # eliminar tags de script y style
                script.extract()
            textos.append(soup.get_text(separator='\n', strip=True))
            print(" -> Contenido extraído con éxito.")
        except requests.exceptions.RequestException as e:
            print(f" -> No se pudo acceder a {link}. Error: {e}")
            continue
    return textos

# --- Cargar GPT-Neo local ---
def cargar_modelo():
    print("\nCargando el modelo de IA...")
    print("AVISO: La primera vez, se descargarán varios gigabytes. Ten paciencia.")
    try:
        # El modelo se descargará y guardará en caché automáticamente
        sys.stderr = original_stderr # Restaurar stderr para ver el progreso de la descarga
        generator = pipeline("text-generation", model="gpt2-large")
        sys.stderr = open(os.devnull, 'w') # Ocultar de nuevo
        print("Modelo cargado con éxito.")
        return generator
    except Exception as e:
        sys.stderr = original_stderr # Asegurarse de restaurar en caso de error
        print(f"Error al cargar el modelo: {e}")
        print("Asegúrate de tener 'torch' y 'transformers' instalados.")
        return None

# --- Lógica Principal ---
if __name__ == "__main__":
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
    else:
        print("Uso: py gpt_tor_ahmia.py <término de búsqueda>")
        sys.exit(1)

    links = buscar_ahmia(query)

    if not links:
        print("\nNo se encontraron enlaces o hubo un error en la búsqueda. Terminando script.")
    else:
        print("\nLinks encontrados:", links)
        contenido = leer_links(links)
        
        if not contenido:
            print("\nNo se pudo leer contenido de ningún enlace. Terminando script.")
        else:
            texto_para_modelo = "\n\n---\n\n".join(contenido)
            
            generator = cargar_modelo()

            if generator:
                # --- Generar resumen ---
                prompt = f"""
Eres un asistente de análisis inteligente. Tu tarea es analizar el siguiente texto extraído de varias páginas web sobre el tema '{query}'. El texto puede estar desordenado. Ignora la información irrelevante como menús de navegación, publicidad o metadatos. Concéntrate únicamente en la información principal.

Después de analizar, genera un resumen conciso en español con la siguiente estructura:

1.  **Introducción General:** Un párrafo breve que describa el tipo de contenido encontrado (por ejemplo, "se encontraron artículos sobre X" o "se encontraron películas para descargar sobre Y").

2.  **Puntos Clave:** Para cada tema o elemento principal encontrado, crea un párrafo separado que describa sus detalles más importantes (como título, año, género, director, descripción de la trama, etc., si aplica).

Aquí está el texto para analizar:
---
{texto_para_modelo}
---

Análisis y Resumen Estructurado:
"""
                
                print("\nGenerando resumen con GPT-Neo...")
                try:
                    resultado = generator(prompt, max_length=350, num_return_sequences=1, temperature=0.7)
                    print("\n--- Resumen GPT-Neo ---")
                    print(resultado[0]['generated_text'])
                except Exception as e:
                    sys.stderr = original_stderr # Asegurarse de restaurar en caso de error
                    print(f"Error durante la generación de texto: {e}")

# --- Restaurar stderr ---
sys.stderr.close()
sys.stderr = original_stderr
