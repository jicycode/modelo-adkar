"""
Debug script - Test the web server
"""
import sys
import traceback

try:
    print("1. Importando webserver...")
    from webserver import start_server
    
    print("2. Iniciando servidor en puerto 8521...")
    start_server(8521)
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    traceback.print_exc()
    sys.exit(1)
