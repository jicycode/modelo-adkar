"""
Visualización ASCII para terminal - Demostración rápida con empleados
"""
import os
import time
import sys
from model import AdoptionModel


def clear_screen():
    """Limpia la pantalla"""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_employees_list(model, max_show=10):
    """Muestra lista de empleados con su estado"""
    employees = []
    for agent in model.agents_list[:max_show]:
        status = "🟢" if agent.state == 2 else ("🟡" if agent.state == 1 else "🔴")
        name = agent.name[:12].ljust(12)
        employees.append(f"  {status} {name} D:{agent.desire:.1f} K:{agent.knowledge:.1f}")
    
    return employees


def show_setup_menu():
    """Muestra menú de configuración inicial"""
    clear_screen()
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                   ⚙️  CONFIGURACIÓN DE LA SIMULACIÓN                     ║
╚═══════════════════════════════════════════════════════════════════════════╝

""")
    
    while True:
        try:
            dias = input("¿Cuántos días deseas simular? (1-365): ")
            dias = int(dias)
            if 1 <= dias <= 365:
                return dias
            else:
                print("❌ Por favor ingresa un número entre 1 y 365")
        except ValueError:
            print("❌ Entrada inválida. Ingresa un número entero.")


def run_ascii_demo(steps=None, delay=0.5):
    """Ejecuta la simulación con visualización ASCII"""
    
    # Si no se especifica steps, pedir al usuario
    if steps is None:
        dias = show_setup_menu()
        steps = dias  # 1 día = 1 paso en la simulación
    
    # Crear modelo
    model = AdoptionModel(
        n_agents=15,  # Usar la cantidad de empleados en CSV
        width=10,
        height=10,
        ai_fear=0.5,
        training=False,
        incentives=False,
        benefit=False
    )
    
    step = 0
    
    while step < steps:
        clear_screen()
        
        employees_list = display_employees_list(model, max_show=15)
        
        # Dividir en 2 columnas (8 arriba, 7 abajo)
        col1 = employees_list[:8]
        col2 = employees_list[8:15]
        
        # Rellenar con líneas vacías si es necesario
        while len(col1) < 8:
            col1.append(" " * 40)
        while len(col2) < 7:
            col2.append(" " * 40)
        
        print(f"""
╔═══════════════════════════════════════════════════════════════════════════╗
║           🤖 SIMULACIÓN MULTI-AGENTE: ADOPCIÓN DE IA                     ║
║                           Día: {step:3d} / {steps:3d}                                   ║
╚═══════════════════════════════════════════════════════════════════════════╝

╔═══════════════════════════════════════════════════════════════════════════╗
║ 🎛️  CONTROLES                      │ 👥 EMPLEADOS (15 TOTAL)             ║
╟───────────────────────────────────┼─────────────────────────────────────╢
║ Miedo IA      [{'='*5 + '-'*5}] {model.ai_fear:.1f}    │{col1[0]:>39} ║
║ Training      {'[ON] ' if model.training else '[OFF]':>18}      │{col1[1]:>39} ║
║ Incentivos    {'[ON] ' if model.incentives else '[OFF]':>18}      │{col1[2]:>39} ║
║ Beneficio     {'[ON] ' if model.benefit else '[OFF]':>18}      │{col1[3]:>39} ║
║                                    │{col1[4]:>39} ║
║ [▶ START]  [⟲ RESET]              │{col1[5]:>39} ║
║                                    │{col1[6]:>39} ║
║                                    │{col1[7]:>39} ║
╟───────────────────────────────────┼─────────────────────────────────────╢
║                                    │{col2[0]:>39} ║
║                                    │{col2[1]:>39} ║
║                                    │{col2[2]:>39} ║
║                                    │{col2[3]:>39} ║
║                                    │{col2[4]:>39} ║
║                                    │{col2[5]:>39} ║
║                                    │{col2[6]:>39} ║
╟───────────────────────────────────┴─────────────────────────────────────╢
║ 📊 MÉTRICAS EN TIEMPO REAL                                              ║
╟───────────────────────────────────────────────────────────────────────────╢
║                                                                            ║
║ Adopción (%): {model.get_adoption_rate():6.1f}% [{'█'*int(model.get_adoption_rate()/10)}{'░'*(10-int(model.get_adoption_rate()/10))}]
║                                                                            ║
║ Desire avg:   {model.get_desire_avg():.2f}   Knowledge avg: {model.get_knowledge_avg():.2f}   Ability avg: {model.get_ability_avg():.2f}
║                                                                            ║
║ Adoptantes: {model.get_adopters_count():3d} 🟢  │  Indecisos: {model.get_undecided_count():3d} 🟡  │  Rechazantes: {model.get_rejectors_count():3d} 🔴
║                                                                            ║
╚════════════════════════════════════════════════════════════════════════════╝
""")
        
        # Simular un paso
        model.step()
        step += 1
        
        time.sleep(delay)
    
    print("\n✅ Simulación completada!")


if __name__ == "__main__":
    try:
        # Permitir especificar días como argumento: python demo_ascii.py 30
        dias = None
        if len(sys.argv) > 1:
            dias = int(sys.argv[1])
        
        run_ascii_demo(steps=dias, delay=0.3)
    except KeyboardInterrupt:
        print("\n❌ Simulación interrumpida por el usuario")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
