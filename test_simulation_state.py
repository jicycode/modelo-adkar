#!/usr/bin/env python
"""Test para verificar SimulationState de webserver.py"""

from model import AdoptionModel
import json

class SimulationState:
    """Mantiene el estado de la simulación"""
    def __init__(self):
        print("Inicializando SimulationState...")
        self.model = AdoptionModel(
            n_agents=15,
            width=10,
            height=10,
            ai_fear=0.5,
            training=False,
            incentives=False,
            benefit=False
        )
        print(f"Modelo creado con {len(self.model.agents_list)} agentes")
        self.running = True
        self.steps = 0
        self.total_steps = 365
        print("SimulationState inicializado correctamente")
    
    def get_state(self):
        """Retorna el estado actual como JSON"""
        agent_data = []
        for agent in self.model.agents_list:
            agent_data.append({
                "id": agent.unique_id,
                "name": agent.name,
                "state": agent.state,
                "emoji": agent.get_emoji(),
                "awareness": round(agent.awareness, 2),
                "desire": round(agent.desire, 2),
                "knowledge": round(agent.knowledge, 2),
                "ability": round(agent.ability, 2),
                "reinforcement": round(agent.reinforcement, 2),
            })
        
        return {
            "step": self.steps,
            "total_steps": self.total_steps,
            "running": self.running,
            "agents": agent_data,
            "metrics": {
                "adoption_rate": round(self.model.get_adoption_rate(), 1),
                "desire_avg": round(self.model.get_desire_avg(), 2),
                "knowledge_avg": round(self.model.get_knowledge_avg(), 2),
                "ability_avg": round(self.model.get_ability_avg(), 2),
                "adopters": self.model.get_adopters_count(),
                "undecided": self.model.get_undecided_count(),
                "rejectors": self.model.get_rejectors_count(),
            },
            "controls": {
                "ai_fear": round(self.model.ai_fear, 2),
                "training": self.model.training,
                "incentives": self.model.incentives,
                "benefit": self.model.benefit,
            }
        }

print("=== TEST SimulationState ===")
simulation = SimulationState()

print("\n=== Obteniendo estado ===")
state = simulation.get_state()

print(f"\nResultado get_state():")
print(f"  - Agentes en respuesta: {len(state['agents'])}")
print(f"  - Total steps: {state['total_steps']}")
print(f"  - Step actual: {state['step']}")
print(f"  - Métricas adopción: {state['metrics']['adoption_rate']}%")

if len(state['agents']) > 0:
    print(f"\nPrimer agente en respuesta:")
    agent = state['agents'][0]
    print(f"  - Nombre: {agent['name']}")
    print(f"  - Emoji: {agent['emoji']}")
    print(f"  - Desire: {agent['desire']}")
else:
    print("ERROR: No hay agentes en la respuesta!")

# Serializar a JSON
print("\n=== Probando JSON serialization ===")
try:
    json_str = json.dumps(state)
    print(f"✓ JSON serializado correctamente ({len(json_str)} bytes)")
    parsed = json.loads(json_str)
    print(f"✓ JSON parseado correctamente")
    print(f"  - Agentes parseados: {len(parsed['agents'])}")
except Exception as e:
    print(f"ERROR: {e}")
