<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:7F00FF,50:E100FF,100:FF6A00&height=200&section=header&text=Momentum.AI&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=AI-Powered%20Enterprise%20Workspace%20Platform&descAlignY=60&descSize=20" width="100%"/>

![Next.js](https://img.shields.io/badge/Next.js_14-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django_DRF-092E20?style=for-the-badge&logo=django&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=for-the-badge&logo=rabbitmq&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

**Projects, CRM, workflows and a team of AI agents, all in one workspace.**

⭐ **If you like this project, please give it a star!** ⭐

</div>

---

## ✨ What is Momentum.AI?

Momentum.AI is a full-stack **AI workspace platform** built as microservices. Teams manage projects and tasks, run a CRM, automate workflows and work with **AI agents** that can search the web, analyse data and run code, all updated live in the browser.

## 🚀 Features

- 🤖 **Multi-model AI agents**: OpenAI (GPT-4o), Anthropic (Claude), Google (Gemini) and local **Ollama** models, with an orchestrator and a collaboration hub so agents can work together
- 🧬 **Genesis agent generator**: create new specialised agents from a description
- 🛠️ **Agent tools**: web search, web fetch, data analyser and code executor
- 🧠 **Memory**: short-term conversation buffer plus a **ChromaDB** vector store for semantic recall
- 📋 **Project management**: projects in grid and list views, nested task hierarchy, search and filters
- 🤝 **CRM service** (Django REST Framework) with Celery workers for background jobs
- ⚙️ **Workflow engine** (Express) for automations
- ⚡ **Realtime service** (Socket.io) for live updates
- 🔌 **MCP server** so AI assistants can use the platform's tools
- 🎨 Modern Next.js 14 UI: dashboard, gallery, automations, analytics, settings, dark/light theme

## 🏗️ Architecture

~~~
User ─► Next.js 14 ─► Nginx ─► API Gateway (FastAPI)
                                   │
       ┌───────────────┬───────────┼──────────────┬────────────────┐
       ▼               ▼           ▼              ▼                ▼
 Agents Service   CRM Service  Workflow Engine  Realtime        MCP Server
 (FastAPI)        (Django DRF) (Express)        (Socket.io)     (MCP SDK)
       │               │           │              │
       └──── PostgreSQL · Redis · RabbitMQ · ChromaDB ────┘
~~~

| Service | Port | Tech |
|---|---|---|
| Frontend | 3000 | Next.js 14 |
| API Gateway | 8000 | FastAPI |
| Agents Service | 8001 | FastAPI |
| CRM Service | 8002 | Django DRF |
| Workflow Engine | 8003 | Express |
| Realtime Service | 8004 | Socket.io |
| MCP Server | 3100 | MCP SDK |
| PostgreSQL / Redis / RabbitMQ | 5432 / 6379 / 5672 | Data, cache, messaging |

## ⚡ Quick Start

~~~bash
git clone https://github.com/npoluri1/Momentum.AI.git
cd Momentum.AI

# Start the whole stack (all services + databases)
make dev            # = docker compose -f infra/docker-compose.yml up --build
~~~

Then open **http://localhost:3000**. Add your model API keys (OpenAI / Anthropic / Gemini) in the environment files, or use **Ollama** for free local models.

Other useful commands: make up, make down, make logs, make ps, make clean.

## 📁 Project Structure

~~~
Momentum.AI/
├── frontend/              # Next.js 14 + Tailwind UI
├── backend/
│   ├── api-gateway/       # FastAPI gateway: auth, rate limit, routing
│   ├── agents-service/    # AI agents, orchestrator, memory, tools
│   ├── crm-service/       # Django REST Framework CRM + Celery
│   ├── workflow-engine/   # Express automations
│   ├── realtime-service/  # Socket.io live updates
│   └── mcp-server/        # Model Context Protocol server
├── infra/                 # docker-compose (dev/prod) + nginx
└── shared/
~~~

## 📚 Docs

[System architecture](SYSTEM_ARCHITECTURE.md) · [AI agents](AI_AGENTS.md) · [Quick start](QUICK_START.md) · [Launch handbook](LAUNCH_HANDBOOK.md)

## 🤝 Contributing

Issues and pull requests are welcome. If this project helps you, a ⭐ helps others find it.

<div align="center">

Made with ❤️ by [npoluri1](https://github.com/npoluri1)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:FF6A00,50:E100FF,100:7F00FF&height=100&section=footer" width="100%"/>

</div>
