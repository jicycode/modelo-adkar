"""
Launcher - Inicia la simulación y abre el navegador
"""
import sys
import time
import webbrowser
from threading import Thread
from webserver import start_server

def open_browser():
    """Abre el navegador después de un pequeño delay"""
    time.sleep(2)
    webbrowser.open('http://localhost:8521')

if __name__ == '__main__':
    try:
        print("🚀 Iniciando Simulación Multi-Agente...")
        browser_thread = Thread(target=open_browser, daemon=True)
        browser_thread.start()
        start_server(8521)
    except KeyboardInterrupt:
        print("\n❌ Aplicación cerrada")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
