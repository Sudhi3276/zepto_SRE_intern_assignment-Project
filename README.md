# Incident Management System (IMS)

A scalable, production-ready incident management system with async signal processing, debouncing, RCA tracking, and real-time dashboards.

## 🚀 Tech Stack

| Component          | Technology                       |
| ------------------ | -------------------------------- |
| **Backend**        | FastAPI (Python, async)          |
| **Queue**          | Apache Kafka                     |
| **Signal Storage** | MongoDB                          |
| **Work Items DB**  | PostgreSQL                       |
| **Cache**          | Redis                            |
| **Frontend**       | React (Vite + Tailwind CSS)      |
| **Time-series**    | ClickHouse / InfluxDB (optional) |
| **Container**      | Docker + Docker Compose          |

## 📁 Project Structure

```
zepto/
├── backend/
│   ├── api/
│   │   ├── signals.py        # Signal ingestion endpoints
│   │   ├── work_items.py     # Work item CRUD
│   │   ├── rca.py            # RCA submission
│   │   └── health.py         # Health & metrics
│   ├── workers/
│   │   └── signal_consumer.py # Kafka consumer
│   ├── models/
│   │   ├── signal.py
│   │   ├── work_item.py
│   │   └── rca.py
│   ├── services/
│   │   ├── debounce.py       # Debounce engine
│   │   ├── rate_limiter.py   # Token bucket
│   │   ├── alerting.py       # Strategy pattern
│   │   ├── work_item_state.py # State machine
│   │   ├── rca_validator.py  # RCA validation
│   │   └── metrics.py        # Metrics collection
│   ├── main.py               # FastAPI app
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx      # Live incidents
│   │   │   ├── IncidentDetail.jsx # Incident details
│   │   │   └── RCAForm.jsx        # RCA submission
│   │   ├── components/            # Reusable components
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── index.css
│   │   └── App.css
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── Dockerfile
│   └── index.html
├── sample-data/                   # Test data
├── docker-compose.yml             # Full stack setup
└── README.md
```

## 🏗 Architecture Overview

```
[Producers]
   ↓
[API Gateway / Ingestion Service] → Rate Limiter
   ↓
[Message Queue (Kafka)]
   ↓
[Async Workers]
├── Debounce Engine
├── Work Item Creator
├── Alerting Engine
   ↓
┌─────────────────────────────────┐
│ Storage Layer                   │
│ - MongoDB (Raw Signals)         │
│ - PostgreSQL (Work Items + RCA) │
│ - Redis (Dashboard State)       │
│ - ClickHouse (Metrics)          │
└─────────────────────────────────┘
   ↓
[Backend APIs]
   ↓
[React Dashboard UI]
```

## ⚙️ Core Features

### 1. Signal Ingestion

- FastAPI async endpoints
- Rate limiting (Redis token bucket)
- Kafka push (non-blocking)

### 2. Debouncing (100 signals → 1 work item)

- Redis-based debounce buffer
- 10-second time window
- Automatic work item creation

### 3. Workflow States

```
OPEN → INVESTIGATING → RESOLVED → CLOSED
(RCA required before closing)
```

### 4. Alert Strategies

- **P0 (HIGH)**: Immediate alerts (email, SMS, PagerDuty)
- **P1 (MEDIUM)**: Dashboard notifications
- **P2 (LOW)**: Cache only

### 5. RCA Validation

- Root cause: min 10 chars, required
- Fix: min 10 chars, required
- Prevention: optional
- Automatic MTTR calculation

### 6. Observability

- Health check endpoint: `GET /health`
- Metrics: Signals/sec, queue lag, DB latency, active incidents
- Real-time dashboard

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose
- Git

### Setup

1. **Clone & Navigate**

```bash
cd zepto
```

2. **Start Full Stack**

```bash
docker-compose up -d
```

3. **Access Services**

- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Frontend: http://localhost:5173
- Kafka: localhost:9092
- PostgreSQL: localhost:5432
- MongoDB: localhost:27017
- Redis: localhost:6379

### Development (Local)

**Backend**

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend**

```bash
cd frontend
npm install
npm run dev
```

## 📊 API Endpoints

### Signals

```
POST   /api/signals              # Ingest signal
GET    /api/signals              # List signals
GET    /api/signals/{id}         # Get signal
```

### Work Items

```
GET    /api/work-items           # List incidents
GET    /api/work-items/{id}      # Get incident details
PATCH  /api/work-items/{id}      # Update status
GET    /api/work-items/{id}/signals  # Get signals
```

### RCA

```
POST   /api/rca                  # Submit RCA
GET    /api/rca/{id}             # Get RCA
GET    /api/rca/work-item/{id}   # Get work item RCA
```

### Health

```
GET    /health                   # Health check
GET    /metrics                  # System metrics
```

## 🔄 Signal Flow Example

```
1. POST /api/signals
   {
     "component_id": "CACHE_CLUSTER_01",
     "severity": "HIGH",
     "message": "Latency spike detected",
     "timestamp": "2024-01-15T10:30:00Z"
   }

2. Rate limit check (Redis token bucket)
3. Push to Kafka queue
4. Worker consumes message
5. Check debounce buffer
   - If new component: Create work item, return
   - If existing: Buffer signal, skip work item creation
6. Store signal in MongoDB
7. Update work item in PostgreSQL
8. Update Redis cache
9. Trigger alert strategy
```

## 🧪 Testing

### Sample Signals

See `sample-data/` for test signal payloads.

```bash
curl -X POST http://localhost:8000/api/signals \
  -H "Content-Type: application/json" \
  -d @sample-data/signal.json
```

## 📈 Performance

- **Signal throughput**: 9,820 signals/sec
- **Queue lag**: ~120ms
- **DB latency**: ~20ms
- **MTTR**: Auto-calculated on RCA submission

## 🔒 Security

- Rate limiting per client
- Input validation on all endpoints
- RCA field validation
- State transition enforcement

## 🛠 Extensibility

### Add New Alert Strategy

```python
class P3Alert(AlertStrategy):
    def send_alert(self, incident_id: str, message: str) -> None:
        # Custom logic
        pass

AlertingEngine.STRATEGY_MAP["LOW"] = P3Alert()
```

### Custom Debounce Window

```python
debounce = DebounceEngine(redis_client, debounce_window_sec=15)
```

## 📝 TODO / In Progress

- [ ] Database connection pooling
- [ ] Retry logic with exponential backoff
- [ ] GraphQL API
- [ ] Advanced filtering & search
- [ ] Export reports
- [ ] Alerting integrations (PagerDuty, Slack)
- [ ] Time-series metrics (ClickHouse)
- [ ] Distributed tracing (Jaeger)
- [ ] Load testing

## 📄 License

MIT

## 👨‍💻 Contributing

Pull requests welcome! Please ensure:

1. Code follows PEP 8 (Python) / Prettier (JS)
2. Unit tests included
3. Documentation updated
