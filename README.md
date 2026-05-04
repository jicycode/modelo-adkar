# 🤖 Simulación Multi-Agente: Adopción de IA en Organizaciones

## 📋 Descripción General

Este modelo simula el proceso de **adopción de inteligencia artificial (IA)** en una organización de **15 empleados** durante **365 días**. Utiliza el **Marco ADKAR** para modelar los cambios de comportamiento y adopción tecnológica basándose en cinco pilares clave: Awareness, Desire, Knowledge, Ability y Reinforcement.

---

## 🏗️ Arquitectura Técnica

### **Stack Tecnológico**
- **Framework de Simulación**: Mesa 2.1.5 (Python)
- **Servidor Web**: FastAPI + Uvicorn
- **Cliente**: HTML5 + JavaScript (polling cada 500ms)
- **Base de Datos**: CSV (datos_empleados.csv)
- **Topología**: MultiGrid 10x10 (torus - bordes conectados)

### **Estructura de Archivos**
```
simulacion/
├── model.py              # Modelo principal de simulación
├── agents.py             # Definición de agentes con ADKAR
├── webserver.py          # Servidor FastAPI + interfaz HTML
├── run.py                # Punto de entrada
├── datos_empleados.csv   # Datos iniciales de empleados
├── demo_ascii.py         # Visualización ASCII en terminal
└── README.md             # Este archivo
```

---

## 🧠 Modelo ADKAR (5 Pilares de Adopción)

El modelo implementa los cinco componentes ADKAR, cada uno con un rango **0.0 a 1.0**:

| Pilar | Descripción | Efecto en Adopción |
|-------|-------------|-------------------|
| **Awareness** (Conciencia) | Comprensión de la necesidad de cambio | Peso: 15% |
| **Desire** (Deseo) | Voluntad personal de adoptar el cambio | Peso: **20%** (más fuerte) |
| **Knowledge** (Conocimiento) | Competencia técnica sobre IA | Peso: 15% |
| **Ability** (Capacidad) | Habilidad práctica para usar IA | Peso: 15% |
| **Reinforcement** (Refuerzo) | Sostenimiento del cambio en el tiempo | Peso: **20%** (más fuerte) |

### **Fórmula de Presión de Adopción**
```
presión_adopción = (awareness × 0.15) + (desire × 0.20) + (knowledge × 0.15) 
                 + (ability × 0.15) + (reinforcement × 0.20)
```

---

## 👥 Estados de los Agentes (3 Estados)

Cada empleado puede estar en uno de tres estados:

| Estado | Emoji | Descripción | Condición de Transición |
|--------|-------|-------------|------------------------|
| **Rechazante** | 🔴 | Rechaza la IA | presión_adopción ≤ 0.35 |
| **Indeciso** | 🟡 | En proceso de cambio | 0.35 < presión < 0.55 |
| **Adoptante** | 🟢 | Adopta la IA | presión_adopción ≥ 0.55 |

### **Transiciones de Estado**
```
Rechazante (🔴)
    ↓ [si presión_adopción > 0.35]
Indeciso (🟡)
    ↓ [si presión_adopción > 0.55]
Adoptante (🟢)
    ↑ [si presión baja < 0.15] (retroceso)
```

---

## 🎛️ Controles Disponibles en la Interfaz

### **1. Slider de Miedo IA (0.00 - 1.00)**
- **Rango**: 0% a 100%
- **Efecto**: Reduce la presión de adopción
- **Fórmula**: 
  ```
  fear_resistance = miedo_ia × (1 - knowledge) × 0.80
  ```
- **Impacto**: 
  - 🔽 Bajar miedo → Más adoptantes (🟢)
  - 🔼 Subir miedo → Más rechazantes (🔴)

### **2. Training (Capacitación)**
- **Efecto**: Incrementa **Knowledge** y **Ability** (+0.05 cada step)
- **Resultado**: Los empleados adquieren competencia técnica
- **Observación**: Genera transición 🟡 → 🟢

### **3. Incentivos**
- **Efecto**: Incrementa **Desire** y **Reinforcement** (+0.05 cada step)
- **Resultado**: Más motivación y compromiso con el cambio
- **Observación**: Aumenta la "pegajosidad" de la adopción

### **4. Beneficio**
- **Efecto**: Incrementa **Awareness** (+0.05), **Desire** (+0.05) y **Reinforcement** (+0.03)
- **Resultado**: Conciencia de ventajas, mayor motivación y refuerzo del cambio
- **Observación**: Previene regresión de adoptantes a indecisos

---

## 🌍 Dinámicas del Modelo

### **Influencia Social (Vecindario)**
- **Radio**: 8 vecinos (grid Moore - incluye diagonales)
- **Efecto**: Si tus vecinos son adoptantes, hay presión social para adoptar
- **Fórmula**: 
  ```
  social_pressure = 0.10 × (promedio_estado_vecinos / 2)
  ```

### **Presión Neta (Ecuación Final)**
```
presión_neta = presión_adopción + presión_social - resistencia_miedo
```

### **Probabilidades de Transición**
- 🔴 → 🟡: 25% si presión > 0.35
- 🟡 → 🟢: 25% si presión > 0.55
- 🟡 → 🔴: 20% si presión < 0.15
- 🟢 → 🟡: 10% solo si miedo > 0.85 (sin beneficio)

---

## 📊 Métricas en Tiempo Real

La interfaz muestra continuamente:

| Métrica | Descripción |
|---------|-------------|
| **Adopción %** | Porcentaje de empleados en estado 🟢 |
| **Desire promedio** | Media de deseo de todos los agentes |
| **Knowledge promedio** | Media de conocimiento técnico |
| **Ability promedio** | Media de capacidad práctica |
| **🟢 Adoptantes** | Cantidad de empleados adoptando |
| **🟡 Indecisos** | Cantidad en proceso de cambio |
| **🔴 Rechazantes** | Cantidad rechazando la IA |

---

## 📅 Histórico cada 30 Días

El modelo **guarda snapshots automáticamente cada 30 días** de los 365:

```
Día 30  → Snapshot 1 (2% del año)
Día 60  → Snapshot 2 (16% del año)
Día 90  → Snapshot 3 (25% del año)
Día 120 → Snapshot 4 (33% del año)
...
Día 360 → Snapshot 12 (98% del año)
```

Cada snapshot contiene:
- Estado de todos los agentes
- Métricas ADKAR
- Configuración de controles activos
- Tasa de adopción en ese momento

---

## 🚀 Cómo Ejecutar

### **Instalación de Dependencias**
```bash
pip install mesa==2.1.5 fastapi uvicorn numpy pandas matplotlib
```

### **Iniciar Simulación**
```bash
python run.py
```

La interfaz se abrirá en: **http://localhost:8521/**

### **Ejecutar Demo ASCII (terminal)**
```bash
python demo_ascii.py
```

---

## 📈 Escenarios de Ejemplo

### **Escenario 1: Sin Intervención**
```
Día 0:   🟢: 3,  🟡: 5,  🔴: 7  (Adopción: 20%)
Día 30:  🟢: 3,  🟡: 5,  🔴: 7  (Adopción: 20%)
Día 365: 🟢: 3,  🟡: 4,  🔴: 8  (Adopción: 20%)
```
**Resultado**: Sin cambios, la adopción se estanca

### **Escenario 2: Solo Capacitación (Training ON)**
```
Día 0:   🟢: 3,  🟡: 5,  🔴: 7  (Adopción: 20%)
Día 30:  🟢: 8,  🟡: 4,  🔴: 3  (Adopción: 53%)
Día 100: 🟢: 12, 🟡: 2,  🔴: 1  (Adopción: 80%)
```
**Resultado**: Knowledge/Ability aumentan, transiciones 🟡 → 🟢

### **Escenario 3: Capacitación + Incentivos + Beneficio**
```
Día 0:   🟢: 3,  🟡: 5,  🔴: 7  (Adopción: 20%)
Día 50:  🟢: 15, 🟡: 0,  🔴: 0  (Adopción: 100%)
```
**Resultado**: Adopción total en menos de 2 meses

### **Escenario 4: Alto Miedo IA (Miedo: 0.90)**
```
Día 0:   🟢: 3,  🟡: 5,  🔴: 7  (Adopción: 20%)
Día 50:  🟢: 2,  🟡: 1,  🔴: 12 (Adopción: 13%)
```
**Resultado**: Miedo causa regresión; incluso adoptantes retroceden

---

## 🔧 Datos Iniciales (datos_empleados.csv)

El modelo carga **15 empleados** con perfiles ADKAR predefinidos:

```csv
Empleado,Awareness,Desire,Knowledge,Ability,Reinforcement,Estado
Juan,0.6,0.3,0.2,0.1,0.0,Resistente
Ana,0.8,0.7,0.6,0.5,0.3,En adopción
...
Valeria,0.9,0.8,0.9,0.8,0.7,Adoptante
```

- **Resistentes (🔴)**: Valores bajos en todos los pilares
- **En adopción (🟡)**: Valores medios
- **Adoptantes (🟢)**: Valores altos

---

## 🧪 Implementación Técnica

### **Scheduler**
- **Tipo**: RandomActivation (orden aleatorio cada step)
- **Frecuencia**: 0.1 segundos por step
- **Total de steps**: 365 × 10 = 3,650 pasos por simulación

### **Grid**
- **Dimensiones**: 10 × 10 (100 celdas)
- **Topología**: Torus (bordes conectados)
- **Vecindario**: Moore (8 vecinos + centro = 9)

### **Rendering Web**
- **Polling**: Cada 500ms el cliente solicita `/api/state`
- **Respuesta**: JSON con estado actual + 100+ campos
- **Snapshots**: Guardados en memoria (diccionario Python)

---

## 🎓 Interpretación de Resultados

### **¿Cuándo es exitosa la adopción?**
✅ Adopción > 80% después de día 200
✅ Transiciones 🔴 → 🟡 → 🟢 fluidas
✅ Pocos retrocesos (🟢 → 🟡)

### **Factores que aceleran adopción**
1️⃣ **Training activo** (+ Knowledge/Ability)
2️⃣ **Incentivos económicos** (+ Desire/Reinforcement)
3️⃣ **Bajo miedo inicial** (Slider miedo < 0.3)
4️⃣ **Influencia social** (muchos vecinos adoptantes)

### **Factores que ralentizan adopción**
🚫 Miedo IA alto (> 0.7)
🚫 Sin controles activos
🚫 Ausencia de refuerzo (sin beneficio)
🚫 Empleados muy rechazantes inicialmente

---

## 🔍 Detalles de Implementación

### **Archivo: agents.py**
```python
def update_state(self, ai_fear, training_enabled, incentives_enabled, benefit_enabled):
    # Aplicar efectos de controles
    if training_enabled:
        self.knowledge += 0.05
        self.ability += 0.05
    
    # Calcular presión ADKAR
    adkar_pressure = (
        awareness × 0.15 + 
        desire × 0.20 + 
        knowledge × 0.15 + 
        ability × 0.15 + 
        reinforcement × 0.20
    )
    
    # Calcular resistencia por miedo
    fear_resistance = ai_fear × (1 - knowledge) × 0.80
    
    # Presión neta
    net_pressure = adkar_pressure + social_pressure - fear_resistance
    
    # Cambiar estado según presión
    if net_pressure > 0.55:
        self.state = 2  # Adoptante
```

### **Archivo: model.py**
- `load_employees_data()`: Carga CSV con 15 empleados
- `step()`: Ejecuta un paso de simulación
- `get_adoption_rate()`: Calcula % adoptantes
- `get_desire_avg()`: Promedia ADKAR actual

### **Archivo: webserver.py**
- `SimulationState`: Maneja estado global + snapshots
- `/api/state`: Devuelve estado actual (JSON)
- `/api/snapshots`: Devuelve histórico cada 30 días
- `/api/toggle_training|incentives|benefit`: Controla flags

---

## 📌 Notas Importantes

⚠️ **Thread-Safety**: FastAPI maneja automáticamente threading concurrente sin locks
⚠️ **Determinismo**: Usa `RandomActivation` - resultados varían por ejecución
⚠️ **Escala**: Optimizado para 15 agentes; modificar es posible
⚠️ **Miedo**: Es el factor más impactante en la adopción

---

## 🎯 Conclusión

Este modelo demuestra cómo **políticas organizacionales** (Training, Incentivos, Beneficios) pueden acelerar o frenar la adopción de tecnología, y cómo el **miedo individual** es un factor clave que debe ser gestionado mediante educación (Knowledge) y comunicación (Awareness).

**Caso de Uso Real**: Implementar este modelo en tu organización para predecir tiempos de adopción de nuevas herramientas IA y optimizar estrategias de cambio.

---

**Autor**: Sistema de Simulación Multi-Agente  
**Fecha**: Abril 2026  
**Versión**: 1.0 con FastAPI + Snapshots cada 30 días
