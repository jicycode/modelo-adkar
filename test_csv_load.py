"""
Test para verificar que el CSV se carga correctamente
"""
from model import AdoptionModel

# Crear modelo
model = AdoptionModel(
    n_agents=15,
    width=10,
    height=10,
    ai_fear=0.5,
    training=False,
    incentives=False,
    benefit=False
)

# Mostrar agentes cargados
print("\n" + "="*80)
print("✓ AGENTES CARGADOS DESDE CSV")
print("="*80)
print(f"{'ID':<4} {'Nombre':<15} {'State':<10} {'Awareness':<12} {'Desire':<10} {'Knowledge':<10} {'Ability':<10} {'Reinforce':<10}")
print("-"*80)

for agent in model.agents_list:
    state_map = {0: "🔴 Rechazo", 1: "🟡 Indeciso", 2: "🟢 Adoptant"}
    print(f"{agent.unique_id:<4} {agent.name:<15} {state_map[agent.state]:<10} {agent.awareness:<12.2f} {agent.desire:<10.2f} {agent.knowledge:<10.2f} {agent.ability:<10.2f} {agent.reinforcement:<10.2f}")

print("="*80)
print(f"\nTotal de agentes: {len(model.agents_list)}")
print(f"Adoptantes: {model.get_adopters_count()}")
print(f"Indecisos: {model.get_undecided_count()}")
print(f"Rechazantes: {model.get_rejectors_count()}")
