# Getting Started

## Prerequisites

- **Docker** (version 29.1.3 or higher)
- **API Keys** for AI providers (OpenAI, Anthropic, etc.)

## Quick Start

### 1. Start the Gateway

```bash
docker run --rm -p 8787:8787 portkeyai/gateway:latest
```

### 2. Verify It's Running

Open http://localhost:8787/public/ in your browser.

You should see the Portkey Gateway Console.

### 3. Access Points

- **API**: http://localhost:8787/v1
- **Console**: http://localhost:8787/public/

## Next Steps

See [Implementation Plan](implementation-plan.md) for:
1. Configuring AI providers
2. Setting up load balancing
3. Integrating with VS Code

## Troubleshooting

**Port in use?** Change the port:
```bash
docker run --rm -p 9000:8787 portkeyai/gateway:latest
```

**Check logs**:
```bash
docker logs $(docker ps -a --filter "ancestor=portkeyai/gateway:latest" -q)
```
