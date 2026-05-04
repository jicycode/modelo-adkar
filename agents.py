"""
Definición de agentes para la simulación de adopción de IA
"""
from mesa import Agent
import random


class AdoptionAgent(Agent):
    """
    Agente que representa una entidad que puede adoptar o rechazar IA.
    
    Estados: 
    - 0: Rechazante (Rojo 🔴)
    - 1: Indeciso (Amarillo 🟡) 
    - 2: Adoptante (Verde 🟢)
    """
    
    def __init__(self, unique_id, model, name=None, awareness=None, desire=None, 
                 knowledge=None, ability=None, reinforcement=None, initial_state=None):
        super().__init__(unique_id, model)
        
        # Información del empleado
        self.name = name or f"Agent_{unique_id}"
        
        # Si vienen datos, usarlos. Si no, generar aleatorios
        if awareness is not None:
            self.awareness = awareness
            self.desire = desire
            self.knowledge = knowledge
            self.ability = ability
            self.reinforcement = reinforcement
            self.state = initial_state if initial_state is not None else 0
        else:
            # Generar aleatoriamente (modo fallback)
            self.awareness = random.uniform(0.2, 0.9)
            self.desire = random.uniform(0.3, 0.9)
            self.knowledge = random.uniform(0.2, 0.7)
            self.ability = random.uniform(0.2, 0.8)
            self.reinforcement = random.uniform(0.0, 0.7)
            self.state = random.choice([0, 1, 2])
        
        # Historia de cambios
        self.adoption_step = None
    
    def update_state(self, ai_fear, training_enabled, incentives_enabled, benefit_enabled):
        """
        Actualiza el estado del agente basado en el modelo ADKAR.
        
        ADKAR = Awareness + Desire + Knowledge + Ability + Reinforcement
        
        Args:
            ai_fear: Nivel de miedo a la IA (0-1)
            training_enabled: ¿Capacitación activa?
            incentives_enabled: ¿Incentivos activos?
            benefit_enabled: ¿Beneficio reconocido?
        """
        
        # === APLICAR EFECTOS DE CONTROLES AL MODELO ADKAR ===
        
        # TRAINING: Aumenta Knowledge y Ability
        if training_enabled:
            self.knowledge = min(1.0, self.knowledge + 0.05)
            self.ability = min(1.0, self.ability + 0.05)
        # Sin training: mantener valores (no decaer)
        
        # INCENTIVOS: Aumenta Desire y Reinforcement
        if incentives_enabled:
            self.desire = min(1.0, self.desire + 0.05)
            self.reinforcement = min(1.0, self.reinforcement + 0.05)
        # Sin incentivos: mantener valores (no decaer)
        
        # BENEFICIO: Aumenta Awareness, Desire y refuerza el cambio
        if benefit_enabled:
            self.awareness = min(1.0, self.awareness + 0.05)
            self.desire = min(1.0, self.desire + 0.05)
            self.reinforcement = min(1.0, self.reinforcement + 0.03)  # Refuerzo adicional
        # Sin beneficio: mantener valores (no decaer)
        
        # === CALCULAR PRESIÓN DE ADOPCIÓN SEGÚN ADKAR ===
        
        # Cada componente ADKAR contribuye a la presión
        adkar_pressure = (
            self.awareness * 0.15 +      # Conciencia del cambio
            self.desire * 0.20 +          # Deseo de cambiar (factor más fuerte)
            self.knowledge * 0.15 +       # Conocimiento sobre IA
            self.ability * 0.15 +         # Capacidad de adoptarla
            self.reinforcement * 0.20    # Refuerzo del cambio (factor más fuerte)
        )
        
        # Factor de influencia social (vecinos que ya adoptaron)
        neighbors_state = []
        for neighbor in self.model.grid.get_neighbors(self.pos, moore=True, include_center=False):
            if isinstance(neighbor, AdoptionAgent):
                neighbors_state.append(neighbor.state)
        
        social_pressure = 0.0
        if neighbors_state:
            avg_neighbor_state = sum(neighbors_state) / len(neighbors_state)
            social_pressure = 0.10 * (avg_neighbor_state / 2)  # Máximo 0.05
        
        # Resistencia por miedo a IA (mitigada por knowledge)
        # Si tiene mucho conocimiento, el miedo disminuye
        # Efecto: El miedo tiene un impacto MUY FUERTE en la presión de adopción
        fear_resistance = ai_fear * (1 - self.knowledge) * 0.80  # Aumentado de 0.50 a 0.80
        
        # Presión neta total
        net_pressure = adkar_pressure + social_pressure - fear_resistance
        
        # === CAMBIAR ESTADO SEGÚN PRESIÓN ===
        
        if self.state == 0:  # Rechazante 🔴
            # Transición a Indeciso si hay suficiente presión
            if net_pressure > 0.35 and random.random() < 0.25:  # Umbral reducido de 0.5 a 0.35
                self.state = 1
                
        elif self.state == 1:  # Indeciso 🟡
            # Transición a Adoptante si presión aumenta mucho
            if net_pressure > 0.55 and random.random() < 0.25:  # Umbral reducido de 0.65 a 0.55
                self.state = 2
                self.adoption_step = self.model.schedule.steps
            # O volver a Rechazante si presión baja mucho
            elif net_pressure < 0.15 and random.random() < 0.20:  # Umbral reducido de 0.25 a 0.15
                self.state = 0
                
        elif self.state == 2:  # Adoptante 🟢
            # Puede retroceder solo si hay muy alto miedo Y ningún beneficio
            if ai_fear > 0.85 and not benefit_enabled and self.reinforcement < 0.3:
                if random.random() < 0.10:
                    self.state = 1
    
    def step(self):
        """Paso de la simulación"""
        # El modelo actualiza el estado en su step
        pass
    
    def get_color(self):
        """Retorna el color del agente según su estado"""
        colors = {
            0: "#FF4444",  # Rojo 🔴
            1: "#FFAA00",  # Amarillo 🟡
            2: "#44FF44"   # Verde 🟢
        }
        return colors[self.state]
    
    def get_emoji(self):
        """Retorna el emoji del agente"""
        emojis = {
            0: "🔴",
            1: "🟡",
            2: "🟢"
        }
        return emojis[self.state]
