# Programa: get_temp.py
# Descripción:
# Este script realiza web scraping sobre una página HTML local para obtener
# el valor de temperatura actual. Usa requests y BeautifulSoup.
# Autor: Anis Ben Ayed

import requests
from bs4 import BeautifulSoup


def descargar_html(url):
    """Descarga el contenido HTML desde la URL local."""
    try:
        respuesta = requests.get(url)
        respuesta.raise_for_status()
        return respuesta.text

    except requests.exceptions.ConnectionError:
        print(" Error: No se pudo conectar con el servidor local (Live Server apagado o puerto incorrecto).")
        return None

    except requests.exceptions.HTTPError as e:
        print(f" Error HTTP al descargar el HTML: {e}")
        return None

    except requests.exceptions.RequestException as e:
        print(f" Error general al descargar el HTML: {e}")
        return None


def extraer_valor_temp(html):
    """Busca el elemento con id 'temp-local' y devuelve su valor."""
    try:
        soup = BeautifulSoup(html, "html.parser")
        elemento = soup.find(id="temp-local")
        if elemento:
            return elemento.text
        else:
            return "⚠️ Elemento con ID 'temp-local' no encontrado."
    except Exception as e:
        return f" Error al analizar el HTML: {e}"


# Ejecución directa del programa (sin usar if __name__ == "__main__")
url = "http://127.0.0.1:5500/WebScrap/index.html"  # URL del Live Server
html = descargar_html(url)
if html:
    valor = extraer_valor_temp(html)
    print(f"🌡️ Temperatura actual: {valor}")
