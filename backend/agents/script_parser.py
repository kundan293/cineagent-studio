import json
import re
from typing import List, Dict, Any
from backend.config import config

class ScriptParserAgent:
    """Agentic Cinema: Script Breakdown & Ingestion Agent.
    Parses screenplay text, extracting scenes, sluglines, characters, dialogue,
    props, lighting requirements, and emotional beats.
    """
    def __init__(self):
        self.name = "Script Parser Agent"
        self.role = "Screenplay Structure & Scene Breakdown Specialist"

    def run(self, script_text: str) -> Dict[str, Any]:
        logs = [f"[{self.name}] Initiating screenplay parsing process..."]
        
        # Try Gemini API if available
        if config.GEMINI_API_KEY and not config.OFFLINE_MODE:
            try:
                from google import genai
                client = genai.Client(api_key=config.GEMINI_API_KEY)
                prompt = (
                    "You are a professional Hollywood Script Breakdown Supervisor.\n"
                    "Analyze the following screenplay text and return a JSON object with this exact schema:\n"
                    "{\n"
                    '  "title": "Script Title or Unknown",\n'
                    '  "total_scenes": 0,\n'
                    '  "characters": ["CHAR1", "CHAR2"],\n'
                    '  "locations": ["LOC1", "LOC2"],\n'
                    '  "scenes": [\n'
                    '    {\n'
                    '      "scene_number": 1,\n'
                    '      "heading": "EXT. NEO-TOKYO RUNWAY - NIGHT",\n'
                    '      "location_type": "EXT",\n'
                    '      "location": "NEO-TOKYO RUNWAY",\n'
                    '      "time_of_day": "NIGHT",\n'
                    '      "characters_present": ["Kai"],\n'
                    '      "emotional_beat": "High Tension / Cyberpunk Action",\n'
                    '      "action_summary": "Kai waits in neon rain beside his hover bike, communicating with Linda.",\n'
                    '      "props_needed": ["Cybernetic trench coat", "Mag-Lev bike", "Comms earpiece"],\n'
                    '      "lighting_vfx": "Magenta & cyan neon reflections, heavy rain, fog FX, drone searchlight",\n'
                    '      "estimated_screen_time_seconds": 45\n'
                    '    }\n'
                    '  ]\n'
                    "}\n\n"
                    f"Screenplay Text:\n{script_text}\n"
                    "Return ONLY valid JSON."
                )
                response = client.models.generate_content(
                    model=config.DEFAULT_MODEL,
                    contents=prompt
                )
                raw_json = response.text.strip()
                if "```json" in raw_json:
                    raw_json = raw_json.split("```json")[1].split("```")[0].strip()
                elif "```" in raw_json:
                    raw_json = raw_json.split("```")[1].split("```")[0].strip()
                
                parsed_data = json.loads(raw_json)
                logs.append(f"[{self.name}] Successfully extracted {len(parsed_data.get('scenes', []))} scenes using Gemini AI.")
                return {"data": parsed_data, "logs": logs}
            except Exception as e:
                logs.append(f"[{self.name}] Gemini call encountered issue ({str(e)}). Falling back to rule-based parser.")

        # Heuristic / Rule-based parser fallback
        return self._heuristic_parse(script_text, logs)

    def _heuristic_parse(self, script_text: str, logs: List[str]) -> Dict[str, Any]:
        lines = script_text.split('\n')
        scenes = []
        characters = set()
        locations = set()
        title = "NEON ECHOES"

        current_scene = None
        scene_count = 0

        # Title extraction check
        for line in lines[:5]:
            if line.upper().startswith("TITLE:"):
                title = line.split(":", 1)[1].strip()

        # Regex for scene headers (INT., EXT., INT/EXT)
        scene_header_regex = re.compile(r'^(INT\.|EXT\.|INT/EXT\.|EXT/INT\.)\s+(.+)', re.IGNORECASE)
        # Regex for uppercase character dialogue headings
        character_regex = re.compile(r'^[A-Z][A-Z0-9\s\.\-]{2,20}$')

        for line in lines:
            line_str = line.strip()
            if not line_str:
                continue

            # Check for scene heading
            header_match = scene_header_regex.match(line_str)
            if header_match:
                if current_scene:
                    scenes.append(current_scene)

                scene_count += 1
                location_type = header_match.group(1).upper().replace('.', '')
                rest = header_match.group(2)
                
                parts = rest.split('-')
                location = parts[0].strip() if len(parts) > 0 else rest
                time_of_day = parts[-1].strip() if len(parts) > 1 else "DAY"
                locations.add(location)

                current_scene = {
                    "scene_number": scene_count,
                    "heading": line_str,
                    "location_type": location_type,
                    "location": location,
                    "time_of_day": time_of_day,
                    "characters_present": [],
                    "emotional_beat": "Dramatic / High Tension",
                    "action_summary": "",
                    "props_needed": [],
                    "lighting_vfx": f"{time_of_day} atmospheric lighting, fog/rain atmospheric effects",
                    "estimated_screen_time_seconds": 60
                }
                continue

            # If inside scene, check for character or action
            if current_scene:
                if character_regex.match(line_str) and not line_str.startswith("FADE"):
                    char_name = line_str.split('(')[0].strip()
                    if len(char_name) > 1 and char_name not in ["CONT'D", "INTERCUT WITH"]:
                        characters.add(char_name)
                        if char_name not in current_scene["characters_present"]:
                            current_scene["characters_present"].append(char_name)
                else:
                    if len(current_scene["action_summary"]) < 250:
                        current_scene["action_summary"] += (" " + line_str)

        if current_scene:
            scenes.append(current_scene)

        # Infer props and lighting for heuristics
        for sc in scenes:
            summary_lower = sc["action_summary"].lower()
            if "bike" in summary_lower or "car" in summary_lower:
                sc["props_needed"].append("Mag-Lev Bike / Vehicle")
            if "scanner" in summary_lower or "device" in summary_lower:
                sc["props_needed"].append("Plasma-Pulse Scanner")
            if "trench coat" in summary_lower or "coat" in summary_lower:
                sc["props_needed"].append("Cybernetic Trench Coat")
            if not sc["props_needed"]:
                sc["props_needed"] = ["Holographic Data Pad", "Comms Unit"]
            
            sc["action_summary"] = sc["action_summary"].strip() or "Cinematic action beat."

        parsed_data = {
            "title": title,
            "total_scenes": len(scenes),
            "characters": sorted(list(characters)) if characters else ["KAI", "LINDA"],
            "locations": sorted(list(locations)) if locations else ["NEO-TOKYO RUNWAY", "CONTROL TOWER"],
            "scenes": scenes
        }

        logs.append(f"[{self.name}] Parsed {len(scenes)} scenes, {len(parsed_data['characters'])} characters, {len(parsed_data['locations'])} locations.")
        return {"data": parsed_data, "logs": logs}
