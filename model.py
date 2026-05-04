"""
Modelo principal de simulación de adopción de IA
"""
from mesa import Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector
from agents import AdoptionAgent
import numpy as np
import os
import csv


class AdoptionModel(Model):
    """
    Modelo de simulación de adopción de IA con agentes interactivos.
    """
    
    def __init__(self, n_agents=50, width=10, height=10, 
                 ai_fear=0.5, training=False, incentives=False, benefit=False):
        """
        Inicializa el modelo.
        
        Args:
            n_agents: Número de agentes
            width: Ancho de la grid
            height: Alto de la grid
            ai_fear: Nivel inicial de miedo a IA (0-1)
            training: ¿Capacitación activa?
            incentives: ¿Incentivos activos?
            benefit: ¿Beneficio reconocido?
        """
        super().__init__()
        
        self.num_agents = n_agents
        self.width = width
        self.height = height
        
        # Controles
        self.ai_fear = ai_fear
        self.training = training
        self.incentives = incentives
        self.benefit = benefit
        
        # Grid y scheduler
        self.grid = MultiGrid(width, height, torus=True)
        self.schedule = RandomActivation(self)
        
        # Cargar datos de empleados
        employees_data = self.load_employees_data()
        
        # Crear agentes
        self.agents_list = []
        for i in range(self.num_agents):
            # Obtener datos del empleado si existen
            if employees_data and i < len(employees_data):
                emp_data = employees_data[i]
                agent = AdoptionAgent(
                    i, self,
                    name=emp_data.get('name'),
                    awareness=emp_data.get('awareness'),
                    desire=emp_data.get('desire'),
                    knowledge=emp_data.get('knowledge'),
                    ability=emp_data.get('ability'),
                    reinforcement=emp_data.get('reinforcement'),
                    initial_state=emp_data.get('state')
                )
            else:
                # Crear agente aleatorio si no hay datos
                agent = AdoptionAgent(i, self)
            
            self.agents_list.append(agent)
            
            # Posicionamiento aleatorio
            x = self.random.randrange(self.grid.width)
            y = self.random.randrange(self.grid.height)
            self.grid.place_agent(agent, (x, y))
            self.schedule.add(agent)
        
        # Data collection
        self.datacollector = DataCollector(
            model_reporters={
                "Adoption_Rate": self.get_adoption_rate,
                "Desire_Avg": self.get_desire_avg,
                "Knowledge_Avg": self.get_knowledge_avg,
                "Ability_Avg": self.get_ability_avg,
                "Adopters": self.get_adopters_count,
                "Undecided": self.get_undecided_count,
                "Rejectors": self.get_rejectors_count,
            },
            agent_reporters={
                "State": "state",
                "Desire": "desire",
                "Knowledge": "knowledge",
                "Ability": "ability",
            }
        )
    
    def load_employees_data(self, data_file=None):
        """
        Carga datos de empleados desde un archivo CSV.
        
        Args:
            data_file: Ruta del archivo. Si es None, busca datos_empleados.csv
        
        Returns:
            Lista de diccionarios con datos de empleados
        """
        if data_file is None:
            # Buscar archivo por defecto
            default_file = os.path.join(os.path.dirname(__file__), 'datos_empleados.csv')
            if os.path.exists(default_file):
                data_file = default_file
            else:
                return None
        
        if data_file is None or not os.path.exists(data_file):
            return None
        
        try:
            # Mapear estados
            estado_map = {
                'Resistente': 0,
                'En adopción': 1,
                'Adoptante': 2,
            }
            
            employees = []
            with open(data_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    estado_str = row.get('Estado', 'Resistente').strip()
                    estado = estado_map.get(estado_str, 0)
                    
                    emp = {
                        'name': row.get('Empleado', f'Agent_{len(employees)}'),
                        'awareness': float(row.get('Awareness', 0.5)),
                        'desire': float(row.get('Desire', 0.5)),
                        'knowledge': float(row.get('Knowledge', 0.5)),
                        'ability': float(row.get('Ability', 0.5)),
                        'reinforcement': float(row.get('Reinforcement', 0.0)),
                        'state': estado
                    }
                    employees.append(emp)
            
            if employees:
                print(f"✓ Cargados {len(employees)} empleados desde {data_file}")
            return employees if employees else None
        
        except Exception as e:
            print(f"⚠ Error al cargar datos: {e}")
            return None
    
    def step(self):
        """Ejecuta un paso de la simulación"""
        # Actualizar estado de todos los agentes
        for agent in self.agents_list:
            agent.update_state(
                self.ai_fear,
                self.training,
                self.incentives,
                self.benefit
            )
        
        # Scheduler
        self.schedule.step()
        
        # Collect data
        self.datacollector.collect(self)
    
    # ==================== Métricas ====================
    
    def get_adoption_rate(self):
        """Retorna el porcentaje de agentes adoptantes"""
        if len(self.agents_list) == 0:
            return 0
        adoptantes = sum(1 for a in self.agents_list if a.state == 2)
        return (adoptantes / len(self.agents_list)) * 100
    
    def get_adopters_count(self):
        """Cuenta de adoptantes"""
        return sum(1 for a in self.agents_list if a.state == 2)
    
    def get_undecided_count(self):
        """Cuenta de indecisos"""
        return sum(1 for a in self.agents_list if a.state == 1)
    
    def get_rejectors_count(self):
        """Cuenta de rechazantes"""
        return sum(1 for a in self.agents_list if a.state == 0)
    
    def get_desire_avg(self):
        """Promedio de deseo"""
        if len(self.agents_list) == 0:
            return 0
        return np.mean([a.desire for a in self.agents_list])
    
    def get_knowledge_avg(self):
        """Promedio de conocimiento"""
        if len(self.agents_list) == 0:
            return 0
        return np.mean([a.knowledge for a in self.agents_list])
    
    def get_ability_avg(self):
        """Promedio de habilidad"""
        if len(self.agents_list) == 0:
            return 0
        return np.mean([a.ability for a in self.agents_list])
    
    # ==================== Controles ====================
    
    def set_ai_fear(self, value):
        """Ajusta el nivel de miedo a IA"""
        self.ai_fear = max(0, min(1, value))
    
    def toggle_training(self):
        """Activa/desactiva capacitación"""
        self.training = not self.training
    
    def toggle_incentives(self):
        """Activa/desactiva incentivos"""
        self.incentives = not self.incentives
    
    def toggle_benefit(self):
        """Activa/desactiva beneficio"""
        self.benefit = not self.benefit
    
    def reset(self):
        """Reinicia la simulación"""
        self.schedule = RandomActivation(self)
        self.grid = MultiGrid(self.width, self.height, torus=True)
        self.agents_list = []
        
        # Recargar datos
        employees_data = self.load_employees_data()
        
        for i in range(self.num_agents):
            if employees_data and i < len(employees_data):
                emp_data = employees_data[i]
                agent = AdoptionAgent(
                    i, self,
                    name=emp_data.get('name'),
                    awareness=emp_data.get('awareness'),
                    desire=emp_data.get('desire'),
                    knowledge=emp_data.get('knowledge'),
                    ability=emp_data.get('ability'),
                    reinforcement=emp_data.get('reinforcement'),
                    initial_state=emp_data.get('state')
                )
            else:
                agent = AdoptionAgent(i, self)
            
            self.agents_list.append(agent)
            x = self.random.randrange(self.grid.width)
            y = self.random.randrange(self.grid.height)
            self.grid.place_agent(agent, (x, y))
            self.schedule.add(agent)
        
        self.datacollector = DataCollector(
            model_reporters={
                "Adoption_Rate": self.get_adoption_rate,
                "Desire_Avg": self.get_desire_avg,
                "Knowledge_Avg": self.get_knowledge_avg,
                "Ability_Avg": self.get_ability_avg,
                "Adopters": self.get_adopters_count,
                "Undecided": self.get_undecided_count,
                "Rejectors": self.get_rejectors_count,
            },
            agent_reporters={
                "State": "state",
                "Desire": "desire",
                "Knowledge": "knowledge",
                "Ability": "ability",
            }
        )
