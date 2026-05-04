#!/usr/bin/env python3
"""
Guía de Inicio Rápido - Simulación de Adopción de IA
"""

import sys
import subprocess


def print_menu():
    """Muestra el menú principal"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║     🤖 SIMULACIÓN MULTI-AGENTE: ADOPCIÓN DE IA                  ║
║                    GUÍA DE INICIO RÁPIDO                        ║
╚══════════════════════════════════════════════════════════════════╝

Opciones disponibles:

1. 📊 Demo ASCII en Terminal (sin dependencias visuales)
   $ python demo_ascii.py [pasos]
   
2. 🌐 Visualización Web Interactiva (requiere instalación)
   $ python run.py
   
3. 🧪 Ejecutar Tests
   $ python test_model.py
   
4. 📖 Ver Documentación
   $ cat README.md

Ejemplo de uso:

1. Instalar dependencias:
   pip install -r requirements.txt

2. Ejecutar demo rápida (50 pasos):
   python demo_ascii.py 50

3. Ejecutar visualización web:
   python run.py
   (Abre http://localhost:8521 en tu navegador)

╔══════════════════════════════════════════════════════════════════╗
║                    ESTRUCTURA DEL PROYECTO                      ║
╚══════════════════════════════════════════════════════════════════╝

📁 simulacion/
  ├── 📄 run.py              - Entrada principal (web)
  ├── 📄 demo_ascii.py       - Demostración ASCII (terminal)
  ├── 📄 model.py            - Modelo de simulación
  ├── 📄 agents.py           - Definición de agentes
  ├── 📄 visualization.py    - Visualización web
  ├── 📄 test_model.py       - Tests unitarios
  ├── 📄 requirements.txt    - Dependencias
  └── 📄 README.md           - Documentación

╔══════════════════════════════════════════════════════════════════╗
║                    CARACTERÍSTICAS                              ║
╚══════════════════════════════════════════════════════════════════╝

🎛️ CONTROLES:
  • Miedo a IA:    [0.0 - 1.0] - Resistencia a la tecnología
  • Training:      [ON/OFF]    - Capacitación de agentes
  • Incentivos:    [ON/OFF]    - Motivación económica
  • Beneficio:     [ON/OFF]    - Ganancia percibida

👥 ESTADOS DE AGENTES:
  🟢 Verde    - Adoptante (aceptó la IA)
  🟡 Amarillo - Indeciso (evaluando)
  🔴 Rojo     - Rechazante (resistente)

📊 MÉTRICAS:
  • Adopción (%)  - Porcentaje de agentes adoptantes
  • Desire avg    - Promedio de deseo de adopción
  • Knowledge avg - Promedio de conocimiento
  • Ability avg   - Promedio de habilidad técnica

╔══════════════════════════════════════════════════════════════════╗
║                    CÓMO FUNCIONA                                ║
╚══════════════════════════════════════════════════════════════════╝

1. Cada agente tiene:
   - Un estado (Adopter, Undecided, Rejector)
   - Atributos: desire, knowledge, ability
   - Probabilidad de cambiar de estado

2. Cada paso:
   - Los agentes evalúan presiones (training, incentivos, etc.)
   - Aplican resistencia por miedo a IA
   - Pueden cambiar de estado según la lógica

3. Interacción social:
   - Los agentes son influenciados por sus vecinos
   - La adopción se propaga en la grid

4. Métricas:
   - Se recopilan en cada paso
   - Se visualizan en gráficos en tiempo real

""")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        
        if cmd in ["demo", "ascii"]:
            steps = sys.argv[2] if len(sys.argv) > 2 else "50"
            subprocess.run([sys.executable, "demo_ascii.py", steps])
        
        elif cmd in ["run", "web"]:
            subprocess.run([sys.executable, "run.py"])
        
        elif cmd in ["test"]:
            subprocess.run([sys.executable, "test_model.py"])
        
        elif cmd in ["help", "-h", "--help"]:
            print_menu()
        
        else:
            print(f"❌ Comando desconocido: {cmd}")
            print_menu()
    else:
        print_menu()
