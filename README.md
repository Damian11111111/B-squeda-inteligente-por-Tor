
# Buscador IA con Red Tor

Este proyecto utiliza un modelo de lenguaje avanzado (IA) para buscar información en la red Tor a través del motor de búsqueda Ahmia y generar un resumen del contenido encontrado.

## Herramientas y Tecnologías

*   **Lenguaje:** Python 3
*   **Modelo de IA:** `gpt2-large` (aproximadamente 3 GB)
*   **Librerías Principales:** `Transformers`, `PyTorch`, `Requests`, `BeautifulSoup4`
*   **Red:** Se conecta a la red Tor y requiere el Navegador Tor.

## Requisitos Previos

1.  **Python 3:** Asegúrate de tener Python instalado. Durante la instalación en Windows, es recomendable marcar la casilla "Add Python to PATH".
2.  **Navegador Tor:** Debes descargar, instalar y ejecutar el [Navegador Tor (Tor Browser)](https://www.torproject.org/download/). El script asume que el proxy de Tor está en el puerto `9150`.

## Instalación

1.  **Clona o descarga este repositorio** en una carpeta en tu ordenador.
2.  **Abre una terminal** o consola.
3.  **Navega a la carpeta del proyecto.** Por ejemplo:
    ```bash
    cd "C:\Ruta\A\Tu\Carpeta\Busqueda IA ONION"
    ```
4.  **Instala las librerías necesarias** ejecutando el siguiente comando. Esto leerá el archivo `requirements.txt` e instalará todo lo que el script necesita.
    ```bash
    pip install -r requirements.txt
    ```
    *Si el comando `pip` no es reconocido en tu terminal, prueba usando:* `py -m pip install -r requirements.txt`

## Modo de Uso

1.  **Inicia el Navegador Tor** y espera a que se conecte completamente a la red. **Déjalo abierto** en segundo plano para que el proxy esté activo.
2.  Asegúrate de que tu terminal está en la carpeta del proyecto (como en el paso 3 de la instalación).
3.  **Ejecuta el script** con el siguiente formato, reemplazando el texto de ejemplo con tu búsqueda:
    ```bash
    py ia_search.py "el término que quieras buscar"
    ```
    Por ejemplo:
    ```bash
    py ia_search.py "noticias sobre inteligencia artificial"
    ```

### Nota sobre el Primer Uso

La primera vez que ejecutes el script, este necesitará descargar el modelo de IA (`zai-org/GLM-4.6`). Este es un proceso **muy lento** que puede tardar bastante tiempo y descargará aproximadamente **10 GB** de datos. Solo ocurrirá la primera vez. Si la descarga se interrumpe por un error de red, simplemente vuelve a ejecutar el comando para que continúe donde se quedó.
