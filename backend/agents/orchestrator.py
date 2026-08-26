import time
from typing import Dict, Any, List
from backend.agents.script_parser import ScriptParserAgent
from backend.agents.storyboard_agent import StoryboardAgent
from backend.agents.audio_agent import AudioAgent
from backend.agents.logistics_agent import LogisticsAgent

class MasterDirectorOrchestrator:
    """Agentic Cinema Master Director Orchestrator.
    Manages state handoffs across Script Breakdown, Storyboard Visuals,
    Audio Table-Reads, and Production Logistics agents.
    """
    def __init__(self):
        self.script_parser = ScriptParserAgent()
        self.storyboard_agent = StoryboardAgent()
        self.audio_agent = AudioAgent()
        self.logistics_agent = LogisticsAgent()

    def process_screenplay(self, script_text: str) -> Dict[str, Any]:
        start_time = time.time()
        master_logs: List[str] = [
            "[Master Director] Ingesting screenplay into Agentic Cinema Multi-Agent Network...",
            "[Master Director] Triggering Agent 1/4: Script Breakdown Agent"
        ]

        # Step 1: Script Breakdown
        res_parser = self.script_parser.run(script_text)
        parsed_data = res_parser["data"]
        master_logs.extend(res_parser["logs"])

        # Step 2: Storyboard & Visual VFX
        master_logs.append("[Master Director] Triggering Agent 2/4: Storyboard & Visual VFX Agent")
        res_storyboard = self.storyboard_agent.run(parsed_data)
        storyboard_data = res_storyboard["data"]
        master_logs.extend(res_storyboard["logs"])

        # Step 3: Audio Table-Read Synthesis
        master_logs.append("[Master Director] Triggering Agent 3/4: Audio & Speech Table-Read Agent")
        res_audio = self.audio_agent.run(script_text, parsed_data)
        audio_data = res_audio["data"]
        master_logs.extend(res_audio["logs"])

        # Step 4: Production Logistics & Shot Scheduler
        master_logs.append("[Master Director] Triggering Agent 4/4: Production Logistics & Shot Planner Agent")
        res_logistics = self.logistics_agent.run(parsed_data, storyboard_data)
        logistics_data = res_logistics["data"]
        master_logs.extend(res_logistics["logs"])

        elapsed = round(time.time() - start_time, 3)
        master_logs.append(f"[Master Director] Pipeline complete! Multi-Agent execution finished in {elapsed}s.")

        return {
            "status": "success",
            "execution_time_seconds": elapsed,
            "script_summary": parsed_data,
            "storyboard": storyboard_data,
            "audio_studio": audio_data,
            "logistics": logistics_data,
            "agent_logs": master_logs
        }
