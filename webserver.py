"""
Servidor web interactivo con FastAPI
"""
import threading
import time
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from model import AdoptionModel
import uvicorn


class SimulationState:
    def __init__(self):
        self.model = AdoptionModel(n_agents=15, width=10, height=10, ai_fear=0.5, training=False, incentives=False, benefit=False)
        self.running = True
        self.steps = 0
        self.total_steps = 365
        self.snapshots = {}  # Guardar snapshots cada 30 días
        self.last_snapshot_day = 0
    
    def _create_snapshot(self):
        """Crea un snapshot del estado actual"""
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
    
    def get_state(self):
        return self._create_snapshot()
    
    def step(self):
        if self.running:
            self.model.step()
            self.steps += 1
            
            # Guardar snapshot cada 30 días
            if self.steps % 30 == 0 and self.steps > self.last_snapshot_day:
                self.snapshots[self.steps] = self._create_snapshot()
                self.last_snapshot_day = self.steps
            
            if self.steps >= self.total_steps:
                self.steps = 0
                self.snapshots = {}  # Reset snapshots
                self.last_snapshot_day = 0
    
    def reset_model(self):
        self.model = AdoptionModel(n_agents=15, width=10, height=10, ai_fear=0.5, training=False, incentives=False, benefit=False)
        self.running = True
        self.steps = 0
        self.snapshots = {}
        self.last_snapshot_day = 0


# Estado global
simulation = SimulationState()

# Crear aplicación FastAPI
app = FastAPI()

# Agregar CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Simulación Multi-Agente</title>
    <style>
        body { font-family: monospace; background: #0a0e27; color: #e0e0e0; padding: 20px; }
        .grid { display: grid; grid-template-columns: 1fr 2fr 1fr; gap: 20px; }
        .panel { background: rgba(0,255,136,0.1); border: 2px solid #00ff88; padding: 20px; border-radius: 8px; }
        input[type="range"] { width: 100%; }
        input[type="checkbox"] { margin-right: 10px; cursor: pointer; }
        .agents { display: grid; grid-template-columns: repeat(10,1fr); gap: 5px; }
        .agent { aspect-ratio: 1; display: flex; align-items: center; justify-content: center; font-size: 20px; border-radius: 4px; border: 2px solid; }
        .agent.s0 { background: rgba(255,50,50,0.2); border-color: #ff3232; }
        .agent.s1 { background: rgba(255,170,0,0.2); border-color: #ffaa00; }
        .agent.s2 { background: rgba(0,255,136,0.2); border-color: #00ff88; }
        .metric { padding: 10px; background: rgba(0,255,136,0.05); margin: 5px 0; border-left: 3px solid #00ff88; }
        button { padding: 8px 16px; background: #00ff88; color: #000; border: none; border-radius: 4px; cursor: pointer; font-weight: bold; }
        h1 { color: #00ff88; }
        h3 { color: #00ffff; margin-top: 0; }
        .snapshots-section { margin-top: 20px; overflow-x: auto; }
        .snapshot-timeline { display: flex; gap: 10px; padding: 10px 0; }
        .snapshot-item { min-width: 80px; text-align: center; padding: 8px; background: rgba(0,255,136,0.05); border: 1px solid #00ff88; border-radius: 4px; cursor: pointer; transition: all 0.3s; }
        .snapshot-item:hover { background: rgba(0,255,136,0.2); transform: scale(1.05); }
        .snapshot-item.active { background: rgba(0,255,136,0.3); border-color: #00ffff; font-weight: bold; }
        .snapshot-day { font-size: 14px; color: #00ff88; }
        .snapshot-adoption { font-size: 12px; color: #aaa; margin-top: 3px; }
    </style>
</head>
<body>
    <h1>🤖 Simulación Multi-Agente: Adopción de IA</h1>
    <div class="grid">
        <div class="panel">
            <h3>🎛️ Controles</h3>
            <div style="margin: 10px 0;">
                <label>Miedo IA: <span id="fearValue">0.50</span></label>
                <input type="range" id="aiFear" min="0" max="100" value="50" style="width: 100%;">
            </div>
            <div style="margin: 10px 0;">
                <input type="checkbox" id="training"> 
                <label for="training">Capacitación</label> 
                <span id="trainingValue">APAGADO</span>
            </div>
            <div style="margin: 10px 0;">
                <input type="checkbox" id="incentives"> 
                <label for="incentives">Incentivos</label> 
                <span id="incentivesValue">APAGADO</span>
            </div>
            <div style="margin: 10px 0;">
                <input type="checkbox" id="benefit"> 
                <label for="benefit">Beneficio</label> 
                <span id="benefitValue">APAGADO</span>
            </div>
            <button onclick="resetSim()" style="width: 100%; margin-top: 15px;">⟲ RESET</button>
            <div style="margin-top: 20px; font-size: 12px;">
                <div>⏱️ Día: <span id="dayInfo">0</span>/365</div>
                <div>📚 Capacitación: <span id="trainingPercent">0%</span></div>
                <div>💰 Incentivos: <span id="incentivesPercent">0%</span></div>
                <div>✅ Beneficio: <span id="benefitPercent">0%</span></div>
            </div>
        </div>
        
        <div class="panel">
            <h3>👥 Agentes</h3>
            <div class="agents" id="gridContainer"></div>
        </div>
        
        <div class="panel">
            <h3>📊 Métricas</h3>
            <div class="metric">Adopción: <span id="adoptionRate">0</span>%</div>
            <div class="metric">Deseo: <span id="desireAvg">0</span></div>
            <div class="metric">Conocimiento: <span id="knowledgeAvg">0</span></div>
            <div class="metric">Capacidad: <span id="abilityAvg">0</span></div>
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px; margin-top: 15px;">
                <div class="metric"><div style="text-align: center; font-size: 20px;">🟢</div><div id="adopters">0</div></div>
                <div class="metric"><div style="text-align: center; font-size: 20px;">🟡</div><div id="undecided">0</div></div>
                <div class="metric"><div style="text-align: center; font-size: 20px;">🔴</div><div id="rejectors">0</div></div>
            </div>
        </div>
    </div>
    
    <div style="background: rgba(0,255,136,0.1); border: 2px solid #00ff88; padding: 20px; border-radius: 8px; margin-top: 20px;">
        <h3>📅 Histórico (cada 30 días)</h3>
        <div class="snapshots-section">
            <div class="snapshot-timeline" id="snapshotTimeline"></div>
        </div>
    </div>
    
    <script>
        function updateUI(data) {
            document.getElementById('dayInfo').textContent = data.step;
            document.getElementById('trainingPercent').textContent = data.controls.training ? '100%' : '0%';
            document.getElementById('incentivesPercent').textContent = data.controls.incentives ? '100%' : '0%';
            document.getElementById('benefitPercent').textContent = data.controls.benefit ? '100%' : '0%';
            
            document.getElementById('fearValue').textContent = data.controls.ai_fear.toFixed(2);
            document.getElementById('aiFear').value = Math.round(data.controls.ai_fear * 100);
            document.getElementById('trainingValue').textContent = data.controls.training ? 'ENCENDIDO' : 'APAGADO';
            document.getElementById('incentivesValue').textContent = data.controls.incentives ? 'ENCENDIDO' : 'APAGADO';
            document.getElementById('benefitValue').textContent = data.controls.benefit ? 'ENCENDIDO' : 'APAGADO';
            
            document.getElementById('training').checked = data.controls.training;
            document.getElementById('incentives').checked = data.controls.incentives;
            document.getElementById('benefit').checked = data.controls.benefit;
            
            const grid = document.getElementById('gridContainer');
            grid.innerHTML = '';
            data.agents.forEach(agent => {
                const cell = document.createElement('div');
                cell.className = `agent s${agent.state}`;
                cell.textContent = agent.emoji;
                grid.appendChild(cell);
            });
            
            document.getElementById('adoptionRate').textContent = data.metrics.adoption_rate;
            document.getElementById('desireAvg').textContent = data.metrics.desire_avg;
            document.getElementById('knowledgeAvg').textContent = data.metrics.knowledge_avg;
            document.getElementById('abilityAvg').textContent = data.metrics.ability_avg;
            document.getElementById('adopters').textContent = data.metrics.adopters;
            document.getElementById('undecided').textContent = data.metrics.undecided;
            document.getElementById('rejectors').textContent = data.metrics.rejectors;
        }
        
        async function fetchState() {
            try {
                const res = await fetch('/api/state');
                const data = await res.json();
                updateUI(data);
                
                // Cargar snapshots
                const snapshotRes = await fetch('/api/snapshots');
                const snapshotData = await snapshotRes.json();
                updateSnapshotTimeline(snapshotData.snapshots);
            } catch(e) {
                console.error('Error fetching state:', e);
            }
        }
        
        function updateSnapshotTimeline(snapshots) {
            const timeline = document.getElementById('snapshotTimeline');
            timeline.innerHTML = '';
            
            for (const [day, snapshot] of Object.entries(snapshots)) {
                const item = document.createElement('div');
                item.className = 'snapshot-item';
                item.innerHTML = `
                    <div class="snapshot-day">Día ${day}</div>
                    <div class="snapshot-adoption">${snapshot.metrics.adoption_rate}%</div>
                `;
                item.onclick = () => showSnapshot(snapshot, day);
                timeline.appendChild(item);
            }
        }
        
        function showSnapshot(snapshot, day) {
            console.log(`Snapshot Día ${day}:`, snapshot);
            // Mostrar snapshot temporal
            alert(`Día ${day}:\nAdopción: ${snapshot.metrics.adoption_rate}%\nAdoptantes: ${snapshot.metrics.adopters}\nIndecisos: ${snapshot.metrics.undecided}\nRecházantes: ${snapshot.metrics.rejectors}`);
        }
        
        document.getElementById('aiFear').addEventListener('input', (e) => {
            const fearValue = e.target.value / 100;
            document.getElementById('fearValue').textContent = fearValue.toFixed(2);
        });
        
        document.getElementById('aiFear').addEventListener('change', (e) => {
            fetch('/api/set_fear?value=' + (e.target.value / 100));
        });
        
        document.getElementById('training').addEventListener('change', (e) => {
            fetch('/api/toggle_training?value=' + (e.target.checked ? 'true' : 'false'));
        });
        
        document.getElementById('incentives').addEventListener('change', (e) => {
            fetch('/api/toggle_incentives?value=' + (e.target.checked ? 'true' : 'false'));
        });
        
        document.getElementById('benefit').addEventListener('change', (e) => {
            fetch('/api/toggle_benefit?value=' + (e.target.checked ? 'true' : 'false'));
        });
        
        function resetSim() {
            fetch('/api/reset').then(() => {
                setTimeout(fetchState, 500);
            });
        }
        
        setInterval(fetchState, 500);
        fetchState();
    </script>
</body>
</html>
"""


# Rutas FastAPI

@app.get("/", response_class=HTMLResponse)
async def root():
    return HTML_TEMPLATE


@app.get("/api/state")
async def get_state():
    return simulation.get_state()


@app.get("/api/snapshots")
async def get_snapshots():
    """Devuelve todos los snapshots guardados (cada 30 días)"""
    return {"snapshots": simulation.snapshots, "total_snapshots": len(simulation.snapshots)}


@app.get("/api/set_fear")
async def set_fear(value: float):
    simulation.model.ai_fear = max(0, min(1, value))
    return {"status": "ok"}


@app.get("/api/toggle_training")
async def toggle_training(value: str = "false"):
    simulation.model.training = value.lower() == "true"
    return {"status": "ok"}


@app.get("/api/toggle_incentives")
async def toggle_incentives(value: str = "false"):
    simulation.model.incentives = value.lower() == "true"
    return {"status": "ok"}


@app.get("/api/toggle_benefit")
async def toggle_benefit(value: str = "false"):
    simulation.model.benefit = value.lower() == "true"
    return {"status": "ok"}


@app.get("/api/reset")
async def reset():
    simulation.reset_model()
    return {"status": "ok"}


def run_simulation_loop():
    """Ejecuta la simulación en background"""
    while True:
        try:
            simulation.step()
            time.sleep(0.1)
        except Exception as e:
            print(f"Error en simulación: {e}")
            time.sleep(0.1)


def start_server(port=8521):
    """Inicia el servidor web"""
    # Iniciar thread de simulación
    sim_thread = threading.Thread(target=run_simulation_loop, daemon=True)
    sim_thread.start()
    
    print(f"\n╔════════════════════════════════════════════╗")
    print(f"║  🤖 SIMULACIÓN MULTI-AGENTE: ADOPCIÓN IA  ║")
    print(f"║                                            ║")
    print(f"║  ✓ Servidor iniciado en:                  ║")
    print(f"║    http://localhost:{port}/               ║")
    print(f"║                                            ║")
    print(f"║  Presiona Ctrl+C para detener              ║")
    print(f"╚════════════════════════════════════════════╝\n")
    
    # Iniciar servidor uvicorn
    uvicorn.run(app, host="localhost", port=port, log_level="error")


if __name__ == "__main__":
    start_server(8521)
