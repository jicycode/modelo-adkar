"""
Visualización simple de la simulación usando servidor web básico
"""
from model import AdoptionModel
from agents import AdoptionAgent
import json
import webbrowser
from http.server import HTTPServer, SimpleHTTPRequestHandler
import threading
import time
from pathlib import Path


class SimulationVisualizer:
    """Visualizador de simulación con servidor web"""
    
    def __init__(self, model):
        self.model = model
        self.running = True
        self.steps = 0
        self.max_steps = 1000
    
    def get_model_state(self):
        """Obtiene el estado actual del modelo como JSON"""
        agent_data = []
        for agent in self.model.agents_list:
            agent_data.append({
                "id": agent.unique_id,
                "x": agent.pos[0] if agent.pos else 0,
                "y": agent.pos[1] if agent.pos else 0,
                "state": agent.state,
                "color": agent.get_color(),
                "emoji": agent.get_emoji(),
                "desire": round(agent.desire, 2),
                "knowledge": round(agent.knowledge, 2),
                "ability": round(agent.ability, 2),
            })
        
        return {
            "step": self.steps,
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
                "ai_fear": self.model.ai_fear,
                "training": self.model.training,
                "incentives": self.model.incentives,
                "benefit": self.model.benefit,
            }
        }
    
    def run_simulation(self):
        """Ejecuta la simulación en background"""
        while self.running and self.steps < self.max_steps:
            self.model.step()
            self.steps += 1
            time.sleep(0.1)  # 100ms entre pasos


def create_html_visualization():
    """Crea un archivo HTML de visualización"""
    html = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Simulación Multi-Agente: Adopción de IA</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #e0e0e0;
            height: 100vh;
            overflow: hidden;
        }
        
        .container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            grid-template-rows: auto 1fr;
            height: 100vh;
            gap: 20px;
            padding: 20px;
        }
        
        .header {
            grid-column: 1 / -1;
            text-align: center;
            border-bottom: 2px solid #00d4ff;
            padding-bottom: 15px;
        }
        
        .header h1 {
            font-size: 28px;
            color: #00d4ff;
            margin-bottom: 5px;
        }
        
        .header p {
            font-size: 12px;
            color: #888;
        }
        
        .controls-panel {
            background: rgba(30, 60, 100, 0.5);
            border: 1px solid #00d4ff;
            border-radius: 8px;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        
        .control-item {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        
        .control-item label {
            min-width: 120px;
            font-size: 13px;
            font-weight: 600;
            color: #00d4ff;
        }
        
        .control-item input[type="range"] {
            flex: 1;
            height: 6px;
            border-radius: 3px;
            background: #333;
            outline: none;
            cursor: pointer;
        }
        
        .control-item input[type="range"]::-webkit-slider-thumb {
            appearance: none;
            width: 16px;
            height: 16px;
            border-radius: 50%;
            background: #00d4ff;
            cursor: pointer;
            box-shadow: 0 0 8px rgba(0, 212, 255, 0.5);
        }
        
        .control-item input[type="range"]::-moz-range-thumb {
            width: 16px;
            height: 16px;
            border-radius: 50%;
            background: #00d4ff;
            cursor: pointer;
            border: none;
        }
        
        .value {
            min-width: 50px;
            text-align: right;
            color: #44ff44;
            font-weight: bold;
        }
        
        .metrics-panel {
            background: rgba(30, 60, 100, 0.5);
            border: 1px solid #00d4ff;
            border-radius: 8px;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 15px;
            overflow-y: auto;
        }
        
        .metric-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #333;
            padding-bottom: 10px;
        }
        
        .metric-item:last-child {
            border-bottom: none;
        }
        
        .metric-label {
            font-size: 12px;
            color: #aaa;
        }
        
        .metric-value {
            font-size: 18px;
            font-weight: bold;
            color: #44ff44;
        }
        
        .metric-bar {
            width: 100%;
            height: 20px;
            background: #222;
            border-radius: 4px;
            margin-top: 5px;
            overflow: hidden;
        }
        
        .metric-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #44ff44, #00d4ff);
            border-radius: 4px;
            transition: width 0.3s ease;
        }
        
        .grid-container {
            grid-column: 2;
            grid-row: 2;
            background: rgba(20, 40, 80, 0.3);
            border: 2px solid #00d4ff;
            border-radius: 8px;
            padding: 10px;
            display: grid;
            grid-template-columns: repeat(10, 1fr);
            grid-template-rows: repeat(10, 1fr);
            gap: 4px;
        }
        
        .agent-cell {
            background: #111;
            border-radius: 4px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            cursor: pointer;
            transition: all 0.2s;
            box-shadow: 0 0 4px rgba(0, 212, 255, 0.2);
        }
        
        .agent-cell:hover {
            transform: scale(1.1);
            box-shadow: 0 0 12px rgba(0, 212, 255, 0.6);
        }
        
        .agent-cell.state-0 {
            background: rgba(255, 68, 68, 0.1);
            border: 1px solid #FF4444;
        }
        
        .agent-cell.state-1 {
            background: rgba(255, 170, 0, 0.1);
            border: 1px solid #FFAA00;
        }
        
        .agent-cell.state-2 {
            background: rgba(68, 255, 68, 0.1);
            border: 1px solid #44FF44;
        }
        
        .info-panel {
            background: rgba(30, 60, 100, 0.5);
            border: 1px solid #00d4ff;
            border-radius: 8px;
            padding: 15px;
            grid-column: 1 / 2;
            grid-row: 2;
            display: flex;
            flex-direction: column;
            gap: 10px;
            overflow-y: auto;
            font-size: 12px;
        }
        
        .info-title {
            color: #00d4ff;
            font-weight: bold;
            border-bottom: 1px solid #333;
            padding-bottom: 8px;
        }
        
        .info-row {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            padding: 5px 0;
        }
        
        .info-label {
            color: #888;
        }
        
        .info-value {
            color: #44ff44;
            font-weight: bold;
        }
        
        .status {
            text-align: center;
            font-size: 12px;
            color: #888;
            margin-top: auto;
        }
        
        .tooltip {
            position: absolute;
            background: rgba(0, 0, 0, 0.9);
            color: #00d4ff;
            padding: 8px;
            border-radius: 4px;
            font-size: 11px;
            z-index: 1000;
            pointer-events: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 Simulación Multi-Agente: Adopción de IA</h1>
            <p>Mesa Framework | Paso: <span id="step">0</span></p>
        </div>
        
        <div class="controls-panel">
            <div class="info-title">🎛️ CONTROLES</div>
            
            <div class="control-item">
                <label>Miedo IA:</label>
                <input type="range" id="aiFear" min="0" max="100" value="50" step="1">
                <span class="value" id="fearValue">0.50</span>
            </div>
            
            <div class="control-item">
                <label>Training:</label>
                <input type="checkbox" id="training">
                <span class="value" id="trainingValue">OFF</span>
            </div>
            
            <div class="control-item">
                <label>Incentivos:</label>
                <input type="checkbox" id="incentives">
                <span class="value" id="incentivesValue">OFF</span>
            </div>
            
            <div class="control-item">
                <label>Beneficio:</label>
                <input type="checkbox" id="benefit">
                <span class="value" id="benefitValue">OFF</span>
            </div>
        </div>
        
        <div class="grid-container" id="gridContainer"></div>
        
        <div class="info-panel">
            <div class="info-title">📊 MÉTRICAS</div>
            
            <div class="metrics-panel">
                <div class="metric-item">
                    <div>
                        <div class="metric-label">Adopción (%)</div>
                        <div class="metric-value" id="adoptionRate">0.0%</div>
                        <div class="metric-bar">
                            <div class="metric-bar-fill" id="adoptionBar" style="width: 0%"></div>
                        </div>
                    </div>
                </div>
                
                <div class="metric-item">
                    <div>
                        <div class="metric-label">Desire Avg</div>
                        <div class="metric-value" id="desireAvg">0.00</div>
                    </div>
                </div>
                
                <div class="metric-item">
                    <div>
                        <div class="metric-label">Knowledge Avg</div>
                        <div class="metric-value" id="knowledgeAvg">0.00</div>
                    </div>
                </div>
                
                <div class="metric-item">
                    <div>
                        <div class="metric-label">Ability Avg</div>
                        <div class="metric-value" id="abilityAvg">0.00</div>
                    </div>
                </div>
                
                <div class="info-row">
                    <span class="info-label">🟢 Adoptantes:</span>
                    <span class="info-value" id="adopters">0</span>
                </div>
                
                <div class="info-row">
                    <span class="info-label">🟡 Indecisos:</span>
                    <span class="info-value" id="undecided">0</span>
                </div>
                
                <div class="info-row">
                    <span class="info-label">🔴 Rechazantes:</span>
                    <span class="info-value" id="rejectors">0</span>
                </div>
            </div>
            
            <div class="status">
                ✓ Simulación en ejecución...
            </div>
        </div>
    </div>
    
    <div id="tooltip" class="tooltip" style="display: none;"></div>
    
    <script>
        let modelState = null;
        let autoUpdate = true;
        
        // Simular datos (en la versión real vendría del servidor)
        async function fetchModelState() {
            try {
                const response = await fetch('/api/model_state');
                if (response.ok) {
                    modelState = await response.json();
                    updateVisualization();
                }
            } catch (e) {
                console.log('Servidor no disponible aún');
            }
        }
        
        function updateVisualization() {
            if (!modelState) return;
            
            // Actualizar encabezado
            document.getElementById('step').textContent = modelState.step;
            
            // Actualizar controles
            document.getElementById('aiFevalue').textContent = 
                'Miedo IA: ' + (modelState.controls.ai_fear * 100).toFixed(0) + '%';
            
            // Actualizar grid
            const grid = document.getElementById('gridContainer');
            grid.innerHTML = '';
            
            modelState.agents.forEach(agent => {
                const cell = document.createElement('div');
                cell.className = `agent-cell state-${agent.state}`;
                cell.textContent = agent.emoji;
                cell.title = `ID: ${agent.id}\\nDesire: ${agent.desire}\\nKnowledge: ${agent.knowledge}\\nAbility: ${agent.ability}`;
                grid.appendChild(cell);
            });
            
            // Actualizar métricas
            const metrics = modelState.metrics;
            document.getElementById('adoptionRate').textContent = 
                metrics.adoption_rate.toFixed(1) + '%';
            document.getElementById('adoptionBar').style.width = 
                metrics.adoption_rate + '%';
            
            document.getElementById('desireAvg').textContent = 
                metrics.desire_avg.toFixed(2);
            document.getElementById('knowledgeAvg').textContent = 
                metrics.knowledge_avg.toFixed(2);
            document.getElementById('abilityAvg').textContent = 
                metrics.ability_avg.toFixed(2);
            
            document.getElementById('adopters').textContent = 
                metrics.adopters;
            document.getElementById('undecided').textContent = 
                metrics.undecided;
            document.getElementById('rejectors').textContent = 
                metrics.rejectors;
        }
        
        // Event listeners para controles
        document.getElementById('aiFear').addEventListener('input', (e) => {
            const value = e.target.value / 100;
            document.getElementById('fearValue').textContent = value.toFixed(2);
        });
        
        document.getElementById('training').addEventListener('change', (e) => {
            document.getElementById('trainingValue').textContent = e.target.checked ? 'ON' : 'OFF';
        });
        
        document.getElementById('incentives').addEventListener('change', (e) => {
            document.getElementById('incentivesValue').textContent = e.target.checked ? 'ON' : 'OFF';
        });
        
        document.getElementById('benefit').addEventListener('change', (e) => {
            document.getElementById('benefitValue').textContent = e.target.checked ? 'ON' : 'OFF';
        });
        
        // Actualizar cada 500ms
        setInterval(fetchModelState, 500);
        
        // Primera actualización
        fetchModelState();
    </script>
</body>
</html>
"""
    return html


def run_visualization():
    """Crea la visualización"""
    # Esta es una función simplificada
    print("✅ Para ejecutar con visualización web, usa: python run.py")
    return None


if __name__ == "__main__":
    from demo_ascii import run_ascii_demo
    print("Ejecutando demo ASCII...")
    run_ascii_demo(50)
