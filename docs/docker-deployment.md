# Docker Deployment Guide

Complete guide for deploying the AI Load Balancer using Docker containers.

## 🎯 Overview

The AI Load Balancer uses Docker to simplify deployment:
- **Single command startup** with Docker Compose
- **No Python installation required** - everything runs in containers
- **Production-ready** with health checks and auto-restart
- **Config hot-reload** - update tier configs without restarting

## 📋 Prerequisites

- **Docker**: Version 20.10 or higher ([Install Docker](https://docs.docker.com/get-docker/))
- **Docker Compose**: Version 2.0 or higher (included with Docker Desktop)
- **API Keys**: At least one provider API key configured in `.env`

## 🚀 Quick Start

### 1. Configure Environment

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys for the providers you want to use.

### 2. Start Services

```bash
docker-compose up -d
```

This will:
- Pull the Portkey Gateway image
- Build the Smart Proxy image
- Start both services in the background
- Create a Docker network for inter-service communication

### 3. Verify Services

Check that both containers are running:

```bash
docker-compose ps
```

You should see both `ai-gateway` and `ai-proxy` with status "Up (healthy)".

### 4. View Logs

Watch the logs in real-time:

```bash
# All services
docker-compose logs -f

# Proxy only
docker-compose logs -f proxy

# Gateway only
docker-compose logs -f gateway
```

## 🔧 Common Commands

| Command | Description |
|---------|-------------|
| `docker-compose up -d` | Start services in background |
| `docker-compose down` | Stop and remove containers |
| `docker-compose restart` | Restart all services |
| `docker-compose restart proxy` | Restart only the proxy |
| `docker-compose logs -f` | Follow logs |
| `docker-compose ps` | List running containers |
| `docker-compose build` | Rebuild images |
| `docker-compose pull` | Pull latest gateway image |

## ⚙️ Configuration

### Hot-Reloading Configs

The `configs/` directory is mounted as a volume, so you can update tier configurations without restarting:

1. Edit a config file (e.g., `configs/free.json`)
2. Save the file
3. **No restart needed!** - Changes take effect on the next request

### Environment Variables

All environment variables in `.env` are automatically loaded by both containers. Key variables include:

- `OPENAI_API_KEY_1`, `OPENAI_API_KEY_2` - OpenAI keys
- `ANTHROPIC_API_KEY` - Claude API key
- `GOOGLE_API_KEY` - Gemini API key
- `GROQ_API_KEY` - Groq API key
- `OPENROUTER_API_KEY` - OpenRouter API key

See [api-keys.md](api-keys.md) for detailed provider setup.

## 🏥 Health Checks

Both services include health checks:

**Proxy Health Check**:
```bash
curl http://localhost:9999/health
```

Expected response:
```json
{"status": "healthy", "service": "ai-proxy"}
```

**Gateway Health Check**:
```bash
curl http://localhost:8787/health
```

Docker automatically restarts unhealthy containers.

## 🐛 Troubleshooting

### Services Won't Start

**Check logs**:
```bash
docker-compose logs
```

**Common issues**:
- ✅ Port 8787 or 9999 already in use - stop existing services first
- ✅ Missing `.env` file - copy from `.env.example`
- ✅ Invalid API keys - double-check your keys in `.env`

### Gateway Unreachable from Proxy

The proxy connects to the gateway using the Docker network hostname `gateway`. If you see connection errors:

```bash
# Recreate the network
docker-compose down
docker-compose up -d
```

### Config Changes Not Taking Effect

**For tier configs** (`configs/*.json`): Changes should be immediate due to volume mounting.

**For code changes** (`proxy/main.py`): You need to rebuild:
```bash
docker-compose build proxy
docker-compose up -d
```

### Container Keeps Restarting

Check the health status:
```bash
docker-compose ps
docker inspect ai-proxy
```

Most common cause is the gateway not being ready. The proxy has `depends_on: gateway: condition: service_healthy` which waits for the gateway to be healthy before starting.

## 🚀 Production Deployment

### Building for Production

Create an optimized build:

```bash
docker-compose build --no-cache
```

### Resource Limits

Add resource limits in `docker-compose.yml`:

```yaml
services:
  proxy:
    # ... existing config
    deploy:
      resources:
        limits:
          cpus: '1.0'
          memory: 512M
        reservations:
          cpus: '0.5'
          memory: 256M
```

### Persistent Logs

Mount a volume for logs:

```yaml
services:
  proxy:
    # ... existing config
    volumes:
      - ./configs:/app/configs:ro
      - ./logs:/app/logs  # Add this
```

### Environment-Specific Configs

Use different `.env` files:

```bash
# Development
docker-compose --env-file .env.dev up -d

# Production
docker-compose --env-file .env.prod up -d
```

## 🐳 Docker Hub Distribution

To publish your custom proxy image to Docker Hub:

```bash
# Build and tag
docker build -t yourusername/ai-proxy:latest .

# Push to Docker Hub
docker login
docker push yourusername/ai-proxy:latest

# Use in docker-compose.yml
services:
  proxy:
    image: yourusername/ai-proxy:latest
    # Remove 'build' section
```

## 🔗 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Portkey Gateway](https://github.com/Portkey-AI/gateway)
- [Back to Main README](../README.md)
