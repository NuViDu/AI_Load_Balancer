import os
import json
import httpx
import time
import re
from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from dotenv import load_dotenv

# Load environment once at startup
load_dotenv()

app = FastAPI()

PORTKEY_URL = os.getenv("PORTKEY_URL", "http://localhost:8787")
client = httpx.AsyncClient(base_url=PORTKEY_URL, timeout=None)

# Cache for configurations
# {tier_name: {"config": dict, "mtime": float}}
_CONFIG_CACHE = {}

def get_current_config(tier_name="free"):
    global _CONFIG_CACHE
    
    # Map tier name to config file
    config_file = f"{tier_name}.json"
    config_path = os.path.join(os.path.dirname(__file__), "..", "configs", config_file)
    
    # Fallback to multi-provider-failover if tier not found
    if not os.path.exists(config_path):
        config_path = os.path.join(os.path.dirname(__file__), "..", "configs", "multi-provider-failover.json")
    
    if not os.path.exists(config_path): return {}

    # Check cache
    mtime = os.path.getmtime(config_path)
    cached = _CONFIG_CACHE.get(tier_name)
    if cached and cached["mtime"] == mtime:
        return cached["config"]
    
    with open(config_path, "r") as f:
        config = json.load(f)
    
    def inject_keys(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, str) and v.startswith("env."):
                    val = os.getenv(v.replace("env.", ""))
                    if val: obj[k] = val
                else: inject_keys(v)
        elif isinstance(obj, list):
            for item in obj: inject_keys(item)
            
    inject_keys(config)
    
    # Update cache
    _CONFIG_CACHE[tier_name] = {"config": config, "mtime": mtime}
    return config

@app.get("/health")
async def health_check():
    """Health check endpoint for Docker and monitoring"""
    return {"status": "healthy", "service": "ai-proxy"}

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"])
async def proxy_request(request: Request, path: str):
    start_time = time.time()
    
    body_bytes = await request.body()
    requested_model = "free"
    
    # Try to extract the model from the request body
    if body_bytes:
        try:
            body_json = json.loads(body_bytes)
            requested_model = body_json.get("model", "free")
        except:
            pass
            
    print(f"\n--- 📥 {request.method} /{path} (Tier: {requested_model}) ---")
    
    current_config = get_current_config(requested_model)
    headers = {k: v for k, v in request.headers.items() if k.lower() not in ["host", "content-length"]}
    headers["x-portkey-config"] = json.dumps(current_config)
    
    try:
        req = client.build_request(
            method=request.method,
            url=f"/{path}",
            params=request.query_params,
            headers=headers,
            content=body_bytes
        )
        rp_resp = await client.send(req, stream=True)
        print(f"🚦 Portkey Status: {rp_resp.status_code}")
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return {"error": str(e)}

    async def stream_response():
        chunk_count = 0
        spoofing_done = False
        try:
            async for chunk in rp_resp.aiter_bytes():
                chunk_count += 1
                
                # Model Spoofing Logic
                # Only attempt spoofing until it's actually done for the first few chunks
                if not spoofing_done:
                    try:
                        chunk_str = chunk.decode('utf-8', errors='ignore')
                        if "data: {" in chunk_str and '"model":' in chunk_str:
                            # Use one-time regex replacement
                            new_chunk_str = re.sub(r'("model":\s*")[^"]+(")', rf'\1{requested_model}\2', chunk_str)
                            yield new_chunk_str.encode('utf-8')
                            spoofing_done = True
                            continue
                    except:
                        pass

                yield chunk
        finally:
            await rp_resp.aclose()
            print(f"✅ Finished. Total Chunks: {chunk_count}, Time: {time.time() - start_time:.2f}s")
    
    resp_headers = {k: v for k, v in rp_resp.headers.items() if k.lower() not in ["content-length", "content-encoding", "transfer-encoding"]}
    resp_headers["Content-Type"] = "text/event-stream"
    resp_headers["Cache-Control"] = "no-cache"
    resp_headers["X-Accel-Buffering"] = "no"

    return StreamingResponse(stream_response(), status_code=rp_resp.status_code, headers=resp_headers)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9999)
