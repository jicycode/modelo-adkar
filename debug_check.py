#!/usr/bin/env python
"""Debug script para verificar el estado del modelo"""

from model import AdoptionModel
import json

print("=== DEBUG: Verificar modelo ===")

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

print(f"Modelo creado")
print(f"Número de agentes en agents_list: {len(model.agents_list)}")

if len(model.agents_list) > 0:
    print(f"\nPrimer agente:")
    agent = model.agents_list[0]
    print(f"  - ID: {agent.unique_id}")
    print(f"  - Nombre: {agent.name}")
    print(f"  - Estado: {agent.state}")
    print(f"  - Emoji: {agent.get_emoji()}")
    print(f"  - Awareness: {agent.awareness}")
    print(f"  - Desire: {agent.desire}")
    print(f"  - Knowledge: {agent.knowledge}")
    print(f"  - Ability: {agent.ability}")
    print(f"  - Reinforcement: {agent.reinforcement}")
else:
    print("ERROR: No hay agentes en el modelo")

print(f"\nMétricas:")
print(f"  - Adopción rate: {model.get_adoption_rate()}%")
print(f"  - Desire avg: {model.get_desire_avg()}")
print(f"  - Knowledge avg: {model.get_knowledge_avg()}")
print(f"  - Ability avg: {model.get_ability_avg()}")
print(f"  - Adopters: {model.get_adopters_count()}")
print(f"  - Undecided: {model.get_undecided_count()}")
print(f"  - Rejectors: {model.get_rejectors_count()}")

# Probar update_state
print(f"\n=== Probando step ===")
model.step()
print(f"✓ Step ejecutado")

print(f"\nPrimer agente después de step:")
agent = model.agents_list[0]
print(f"  - Desire: {agent.desire}")
print(f"  - Knowledge: {agent.knowledge}")
print(f"  - Ability: {agent.ability}")
