import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from backend.config import config
from backend.agents.orchestrator import MasterDirectorOrchestrator
from backend.mcp_bridge import mcp_bridge

app = FastAPI(
    title=config.APP_NAME,
    version=config.VERSION,
    description="Agentic Cinema Studio - Multi-Agent Network for Film Pre-Production & Virtual Backlot"
)

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
STATIC_DIR = os.path.join(FRONTEND_DIR, "static")
TEMPLATES_DIR = os.path.join(FRONTEND_DIR, "templates")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

orchestrator = MasterDirectorOrchestrator()

class ScriptRequest(BaseModel):
    script_text: str

class MCPExecuteRequest(BaseModel):
    tool_name: str
    arguments: dict = {}

@app.get("/", response_class=HTMLResponse)
async def serve_home(request: Request):
    return FileResponse(os.path.join(TEMPLATES_DIR, "index.html"))

@app.get("/api/sample-script")
async def get_sample_script():
    sample_path = os.path.join(BASE_DIR, "sample_scripts", "cyberpunk_neon.txt")
    if os.path.exists(sample_path):
        with open(sample_path, "r", encoding="utf-8") as f:
            return {"status": "success", "script": f.read()}
    raise HTTPException(status_code=404, detail="Sample script not found")

@app.post("/api/process-script")
async def process_script(req: ScriptRequest):
    if not req.script_text.strip():
        raise HTTPException(status_code=400, detail="Script text cannot be empty.")
    
    result = orchestrator.process_screenplay(req.script_text)
    return JSONResponse(content=result)

@app.get("/api/mcp/tools")
async def get_mcp_tools():
    return {"tools": mcp_bridge.get_tool_definitions()}

@app.post("/api/mcp/execute")
async def execute_mcp_tool(req: MCPExecuteRequest):
    res = mcp_bridge.execute_tool(req.tool_name, req.arguments)
    return JSONResponse(content=res)

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "app_name": config.APP_NAME,
        "offline_mode": config.OFFLINE_MODE,
        "gemini_api_configured": bool(config.GEMINI_API_KEY)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
