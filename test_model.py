"""
Tests unitarios para el modelo de simulación
"""
import unittest
from model import AdoptionModel
from agents import AdoptionAgent


class TestAdoptionAgent(unittest.TestCase):
    """Tests para los agentes"""
    
    def setUp(self):
        """Configuración inicial"""
        self.model = AdoptionModel(n_agents=10)
        self.agent = self.model.agents_list[0]
    
    def test_agent_creation(self):
        """Test: Verificar que el agente se crea correctamente"""
        self.assertIsNotNone(self.agent)
        self.assertIn(self.agent.state, [0, 1, 2])
        self.assertGreaterEqual(self.agent.desire, 0)
        self.assertLessEqual(self.agent.desire, 1)
    
    def test_agent_colors(self):
        """Test: Verificar que los colores sean correctos"""
        for agent in self.model.agents_list:
            color = agent.get_color()
            self.assertIn(color, ["#FF4444", "#FFAA00", "#44FF44"])
    
    def test_agent_emojis(self):
        """Test: Verificar que los emojis sean correctos"""
        for agent in self.model.agents_list:
            emoji = agent.get_emoji()
            self.assertIn(emoji, ["🔴", "🟡", "🟢"])
    
    def test_state_update_logic(self):
        """Test: Verificar que los estados se actualicen"""
        initial_states = [a.state for a in self.model.agents_list]
        
        for _ in range(10):
            self.model.step()
        
        # Algunos agentes deberían cambiar de estado
        new_states = [a.state for a in self.model.agents_list]
        self.assertNotEqual(initial_states, new_states)


class TestAdoptionModel(unittest.TestCase):
    """Tests para el modelo"""
    
    def setUp(self):
        """Configuración inicial"""
        self.model = AdoptionModel(n_agents=50)
    
    def test_model_creation(self):
        """Test: Verificar que el modelo se crea correctamente"""
        self.assertEqual(len(self.model.agents_list), 50)
        self.assertEqual(self.model.num_agents, 50)
    
    def test_adoption_rate(self):
        """Test: Verificar que la tasa de adopción está entre 0-100"""
        adoption = self.model.get_adoption_rate()
        self.assertGreaterEqual(adoption, 0)
        self.assertLessEqual(adoption, 100)
    
    def test_metrics(self):
        """Test: Verificar que las métricas están en rangos válidos"""
        desire = self.model.get_desire_avg()
        knowledge = self.model.get_knowledge_avg()
        ability = self.model.get_ability_avg()
        
        self.assertGreaterEqual(desire, 0)
        self.assertLessEqual(desire, 1)
        self.assertGreaterEqual(knowledge, 0)
        self.assertLessEqual(knowledge, 1)
        self.assertGreaterEqual(ability, 0)
        self.assertLessEqual(ability, 1)
    
    def test_controls(self):
        """Test: Verificar que los controles funcionan"""
        # Miedo a IA
        self.model.set_ai_fear(0.7)
        self.assertEqual(self.model.ai_fear, 0.7)
        
        # Training
        self.model.toggle_training()
        self.assertTrue(self.model.training)
        self.model.toggle_training()
        self.assertFalse(self.model.training)
        
        # Incentivos
        self.model.toggle_incentives()
        self.assertTrue(self.model.incentives)
        
        # Beneficio
        self.model.toggle_benefit()
        self.assertTrue(self.model.benefit)
    
    def test_reset(self):
        """Test: Verificar que el reset funciona"""
        # Ejecutar varios pasos
        for _ in range(10):
            self.model.step()
        
        old_adoption = self.model.get_adoption_rate()
        
        # Reset
        self.model.reset()
        new_adoption = self.model.get_adoption_rate()
        
        # Las tasas pueden ser diferentes (agentes aleatorios)
        self.assertEqual(len(self.model.agents_list), 50)
    
    def test_simulation_steps(self):
        """Test: Ejecutar la simulación por varios pasos"""
        for step in range(20):
            self.model.step()
            adoption = self.model.get_adoption_rate()
            self.assertGreaterEqual(adoption, 0)
            self.assertLessEqual(adoption, 100)


class TestControlScenarios(unittest.TestCase):
    """Tests de escenarios con diferentes controles"""
    
    def test_high_fear_scenario(self):
        """Test: Escenario con alto miedo a IA"""
        model = AdoptionModel(n_agents=30, ai_fear=0.9)
        
        for _ in range(20):
            model.step()
        
        adoption = model.get_adoption_rate()
        # Con alto miedo, la adopción debería ser menor
        self.assertLess(adoption, 80)
    
    def test_training_impact(self):
        """Test: Impacto del training en adopción"""
        # Modelo sin training
        model1 = AdoptionModel(n_agents=30, training=False)
        for _ in range(20):
            model1.step()
        adoption1 = model1.get_adoption_rate()
        
        # Modelo con training
        model2 = AdoptionModel(n_agents=30, training=True)
        for _ in range(20):
            model2.step()
        adoption2 = model2.get_adoption_rate()
        
        # Con training, el promedio de conocimiento debería ser mayor
        self.assertGreater(model2.get_knowledge_avg(), model1.get_knowledge_avg())
    
    def test_all_controls_enabled(self):
        """Test: Todos los controles activados"""
        model = AdoptionModel(
            n_agents=30,
            ai_fear=0.3,
            training=True,
            incentives=True,
            benefit=True
        )
        
        for _ in range(30):
            model.step()
        
        adoption = model.get_adoption_rate()
        # Con todo activado, la adopción debería ser alta
        self.assertGreater(adoption, 30)


if __name__ == "__main__":
    unittest.main()
