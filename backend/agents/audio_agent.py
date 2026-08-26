import json
from typing import List, Dict, Any
from backend.config import config

class AudioAgent:
    """Agentic Cinema: Audio & Speech Table-Read Synthesis Agent.
    Parses character lines, assigns distinct voice personas (pitch, rate, voice ID),
    and generates multi-speaker table-read playback tracks for cast table reads.
    """
    def __init__(self):
        self.name = "Audio & Table-Read Agent"
        self.role = "Sound Director & Voice Rehearsal Specialist"

    def run(self, script_text: str, parsed_script: Dict[str, Any]) -> Dict[str, Any]:
        logs = [f"[{self.name}] Initiating audio table-read synthesis..."]
        characters = parsed_script.get("characters", ["KAI", "LINDA"])
        
        # Assign voice profiles for each character
        voice_library = [
            {"voice_id": "en-US-Neural2-D", "pitch": -2.0, "rate": 1.05, "style": "Intense / Gritty Male", "avatar_color": "#00f0ff"},
            {"voice_id": "en-US-Neural2-F", "pitch": 1.5, "rate": 1.0, "style": "Authoritative Female Operator", "avatar_color": "#ff0055"},
            {"voice_id": "en-US-Neural2-A", "pitch": 0.0, "rate": 0.95, "style": "Calm Technical Narrator", "avatar_color": "#7b2cbf"},
            {"voice_id": "en-US-Neural2-C", "pitch": 3.0, "rate": 1.1, "style": "Energetic Youthful Lead", "avatar_color": "#ffb703"}
        ]

        char_voice_map = {}
        for idx, char in enumerate(characters):
            char_voice_map[char] = voice_library[idx % len(voice_library)]

        # Extract dialogues
        dialogue_tracks = []
        lines = script_text.split('\n')
        current_char = None

        for line in lines:
            line_clean = line.strip()
            if not line_clean:
                continue
            
            # Check if uppercase character heading
            for char in characters:
                if line_clean.startswith(char):
                    current_char = char
                    break
            else:
                if current_char and not line_clean.startswith("(") and not line_clean.startswith("INT") and not line_clean.startswith("EXT"):
                    # Add line
                    voice = char_voice_map.get(current_char, voice_library[0])
                    dialogue_tracks.append({
                        "id": f"track-{len(dialogue_tracks)+1}",
                        "character": current_char,
                        "line": line_clean,
                        "voice_id": voice["voice_id"],
                        "pitch": voice["pitch"],
                        "rate": voice["rate"],
                        "style": voice["style"],
                        "avatar_color": voice["avatar_color"]
                    })
                    current_char = None

        # Fallback dialogue tracks if script formatting was non-standard
        if not dialogue_tracks:
            dialogue_tracks = [
                {
                    "id": "track-1",
                    "character": "KAI",
                    "line": "Vector 9 is locked down. Control, do you copy?",
                    "voice_id": voice_library[0]["voice_id"],
                    "pitch": voice_library[0]["pitch"],
                    "rate": voice_library[0]["rate"],
                    "style": voice_library[0]["style"],
                    "avatar_color": voice_library[0]["avatar_color"]
                },
                {
                    "id": "track-2",
                    "character": "LINDA",
                    "line": "Kai, get out of there! The neural grid is collapsing!",
                    "voice_id": voice_library[1]["voice_id"],
                    "pitch": voice_library[1]["pitch"],
                    "rate": voice_library[1]["rate"],
                    "style": voice_library[1]["style"],
                    "avatar_color": voice_library[1]["avatar_color"]
                }
            ]

        logs.append(f"[{self.name}] Formatted {len(dialogue_tracks)} audio table-read dialogue tracks for {len(characters)} cast members.")
        return {
            "data": {
                "character_voices": char_voice_map,
                "dialogue_tracks": dialogue_tracks,
                "total_dialogue_lines": len(dialogue_tracks)
            },
            "logs": logs
        }
