# 🤖 Kanumuri AI Chatbot

A Generative AI chatbot developed using Python, Streamlit,
Ollama, and Docker, deployed on AWS EC2.

This project demonstrates how to deploy a Large Language Model
using Docker containers and connect it to a web-based chatbot.

## 🌐 Live Application

**Website:** https://kanumuriaitech.com

**AI Chatbot:** https://chatbot.kanumuriaitech.com

## 🚀 Features

- Interactive AI chatbot using Streamlit
- Local LLM inference using Ollama
- Llama 3.2 1B model
- Real-time streaming responses
- Conversation history management
- Clear conversation functionality
- Error handling
- Docker container networking
- Persistent Ollama model storage
- AWS EC2 deployment
- Nginx reverse proxy
- HTTPS access through a custom domain

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | Chatbot user interface |
| Ollama | Running the AI model |
| Llama 3.2 1B | Large Language Model |
| Docker | Containerization |
| Docker Compose | Multi-container management |
| AWS EC2 | Cloud hosting |
| Ubuntu | Operating system |
| Nginx | Reverse proxy |
| Hostinger DNS | Domain management |
| GitHub | Source code management |

## 📁 Project Structure

```text
ollama-chatbot/
├── app.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

### File Descriptions

| File | Description |
|------|-------------|
| app.py | Streamlit chatbot application |
| Dockerfile | Builds the chatbot Docker image |
| compose.yaml | Defines Ollama and chatbot services |
| requirements.txt | Python dependencies |
| .dockerignore | Excludes unnecessary Docker build files |
| .gitignore | Excludes unnecessary Git files |
| README.md | Project documentation |

## 🏗️ Application Architecture

The application uses two Docker containers.

### Container 1: Ollama

- Runs the Ollama API server
- Loads the Llama 3.2 1B model
- Generates AI responses
- Uses port 11434
- Stores models in a persistent Docker volume

### Container 2: Streamlit Chatbot

- Runs the Python chatbot application
- Provides the web interface
- Accepts user questions
- Communicates with Ollama using HTTP requests
- Uses internal port 8501

### Request Flow

```text
User Browser
     |
     v
chatbot.kanumuriaitech.com
     |
     v
Nginx Reverse Proxy
     |
     v
EC2 Host Port 8502
     |
     v
Streamlit Container
Internal Port 8501
     |
     | HTTP API Request
     v
Ollama Container
Port 11434
     |
     v
Llama 3.2 1B
     |
     v
Generated Response
     |
     v
Streamlit Chatbot
     |
     v
User Browser
```

## 🐳 Docker Container Configuration

The project uses Docker Compose to manage both containers.

### Ollama Service

```yaml
ollama:
  image: ollama/ollama:latest
  restart: unless-stopped

  volumes:
    - ollama_data:/root/.ollama

  networks:
    - ai-network
```

### Chatbot Service

```yaml
chatbot:
  build: .
  restart: unless-stopped

  environment:
    OLLAMA_URL: http://ollama:11434
    OLLAMA_MODEL: llama3.2:1b

  ports:
    - "127.0.0.1:8502:8501"

  depends_on:
    - ollama

  networks:
    - ai-network
```

## 🔗 How Docker Containers Communicate

Both containers use the same Docker network:

```yaml
networks:
  ai-network:
```

The chatbot connects to Ollama using:

```text
http://ollama:11434
```

Here:

- `ollama` is the Docker service name.
- `11434` is the Ollama API port.
- Docker automatically resolves the service name.

The Python application sends requests to:

```text
http://ollama:11434/api/chat
```

Ollama processes the question and returns the generated response.

This communication happens inside Docker's private network.

The Ollama API is not directly exposed to the public internet.

## ⚙️ AI Model Configuration

The application uses:

```text
Model: llama3.2:1b
```

Current application settings:

| Parameter | Value |
|-----------|-------|
| Model | llama3.2:1b |
| Maximum history | 6 messages |
| Context window | 1024 tokens |
| Maximum response | 120 tokens |
| Temperature | 0.3 |
| Streaming | Enabled |
| Connection timeout | 10 seconds |
| Read timeout | 180 seconds |

These settings help reduce resource consumption and
improve response speed on CPU-based infrastructure.

## 💻 Run the Project Locally

### Prerequisites

Install:

- Docker Engine or Docker Desktop
- Docker Compose
- Git

Ensure Docker is running.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ollama-chatbot.git
```

```bash
cd ollama-chatbot
```

Replace `YOUR_USERNAME` with your GitHub username.

### Step 2: Build and Start Containers

```bash
docker compose up -d --build
```

This command:

1. Downloads the Ollama Docker image.
2. Builds the Streamlit chatbot image.
3. Creates the Docker network.
4. Creates the persistent Ollama volume.
5. Starts both containers.

### Step 3: Check Container Status

```bash
docker compose ps
```

Both services should be running.

### Step 4: Download the AI Model

```bash
docker compose exec ollama ollama pull llama3.2:1b
```

### Step 5: Verify the Model

```bash
docker compose exec ollama ollama list
```

### Step 6: Open the Chatbot

Open:

http://127.0.0.1:8502

Enter a question such as:

```text
What is Generative AI?
```

The chatbot sends the question to Ollama and displays
the generated response.

## 🔍 Verify Container Communication

Run:

```bash
docker compose exec chatbot python -c \
"import requests; print(requests.get('http://ollama:11434/api/tags', timeout=10).status_code)"
```

Expected output:

```text
200
```

This confirms that the chatbot can reach the Ollama API.

## 📋 Useful Docker Commands

### Check Running Containers

```bash
docker compose ps
```

### View Chatbot Logs

```bash
docker compose logs -f chatbot
```

### View Ollama Logs

```bash
docker compose logs -f ollama
```

### Restart Containers

```bash
docker compose restart
```

### Stop Containers

```bash
docker compose down
```

### Rebuild After Code Changes

```bash
docker compose up -d --build
```

### List Ollama Models

```bash
docker compose exec ollama ollama list
```

### Check Docker Networks

```bash
docker network ls
```

### Check Docker Volumes

```bash
docker volume ls
```

## 💾 Persistent Model Storage

Ollama models are stored using a Docker volume:

```yaml
volumes:
  - ollama_data:/root/.ollama
```

This allows downloaded models to remain available
when the container is recreated.

Avoid running:

```bash
docker compose down -v
```

unless you intentionally want to remove persistent volumes.

## ☁️ AWS Deployment

The chatbot is hosted on an AWS EC2 instance running Ubuntu.

Deployment components:

- AWS EC2 instance
- Docker Engine
- Docker Compose
- Ollama container
- Streamlit container
- Nginx reverse proxy
- Elastic IP
- Custom domain
- HTTPS

Nginx forwards requests from:

```text
https://chatbot.kanumuriaitech.com
```

to:

```text
http://127.0.0.1:8502
```

Docker forwards host port 8502 to Streamlit's internal port 8501.

## 🔮 Future Enhancements

Planned improvements include:

- Machine Learning applications
- Retrieval-Augmented Generation (RAG)
- Agentic AI applications
- Document question-answering
- Improved chatbot interface
- Additional AI models
- Performance optimization
- Automated deployment using GitHub Actions

## 👨‍💻 Author

**Kanumuri Lankababu**

Kanumuri AI Tech

**Website:** https://kanumuriaitech.com

**Live Chatbot:** https://chatbot.kanumuriaitech.com

## 📌 Project Status

✅ AWS EC2 deployment completed

✅ Docker containers running

✅ Ollama and Streamlit connected

✅ Chatbot accessible through custom domain

✅ Streaming responses implemented

🚧 Additional AI projects planned
