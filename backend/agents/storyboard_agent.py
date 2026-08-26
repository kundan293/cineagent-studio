import json
from typing import List, Dict, Any
from backend.config import config

class StoryboardAgent:
    """Agentic Cinema: Storyboard & Visual VFX Agent.
    Transforms scenes into cinematographic shot sequences, generates visual prompts for Imagen 3,
    and formats shot cards with framing, lens, lighting, and composition notes.
    """
    def __init__(self):
        self.name = "Storyboard & Visual VFX Agent"
        self.role = "Cinematographer & Pre-Visualization Director"

    def run(self, parsed_script: Dict[str, Any]) -> Dict[str, Any]:
        logs = [f"[{self.name}] Initiating storyboard and shot panel generation..."]
        scenes = parsed_script.get("scenes", [])
        storyboard_panels = []

        shot_types = [
            {"type": "WIDE ESTABLISHING SHOT", "lens": "24mm Anamorphic", "angle": "Low Angle Eye-Level"},
            {"type": "MEDIUM OVER-THE-SHOULDER", "lens": "50mm Prime", "angle": "Shoulder Level"},
            {"type": "CLOSE-UP TENSION SHOT", "lens": "85mm Macro", "angle": "Tight Subject Tracking"},
            {"type": "DYNAMIC ACTION TRACKING", "lens": "35mm Cine", "angle": "Dutch Angle Tilt"}
        ]

        for scene in scenes:
            scene_num = scene.get("scene_number", 1)
            heading = scene.get("heading", "INT. SCENE - DAY")
            location = scene.get("location", "LOCATION")
            summary = scene.get("action_summary", "")
            chars = scene.get("characters_present", ["CHARACTER"])
            lighting = scene.get("lighting_vfx", "Cinematic dramatic lighting")

            # Create 2 distinct shot panels per scene
            for idx in range(2):
                shot_preset = shot_types[(scene_num + idx) % len(shot_types)]
                panel_id = f"SC{scene_num:02d}-P{idx+1:02d}"
                
                # Imagen / Gemini visual prompt
                visual_prompt = (
                    f"Cinematic movie still, {shot_preset['type']}, {shot_preset['lens']}, {shot_preset['angle']}. "
                    f"Scene: {heading}. Action: {summary}. Characters: {', '.join(chars)}. "
                    f"Lighting/VFX: {lighting}. Unreal Engine 5 render style, 8k resolution, photorealistic cinematic lighting."
                )

                # Generate SVG Mock Visual representation for immediate UI visualization
                svg_graphic = self._generate_panel_svg(panel_id, heading, shot_preset["type"], chars, lighting)

                storyboard_panels.append({
                    "panel_id": panel_id,
                    "scene_number": scene_num,
                    "shot_type": shot_preset["type"],
                    "lens": shot_preset["lens"],
                    "angle": shot_preset["angle"],
                    "heading": heading,
                    "characters": chars,
                    "visual_prompt": visual_prompt,
                    "vfx_notes": lighting,
                    "svg_preview": svg_graphic
                })

        logs.append(f"[{self.name}] Generated {len(storyboard_panels)} storyboard shot panels across {len(scenes)} scenes.")
        return {"data": {"panels": storyboard_panels}, "logs": logs}

    def _generate_panel_svg(self, panel_id: str, heading: str, shot_type: str, characters: List[str], lighting: str) -> str:
        # High quality cinematic vector graphic mock
        is_night = "NIGHT" in heading.upper()
        bg_color = "#0a0d18" if is_night else "#1a2238"
        accent_color = "#00f0ff" if "NEO" in heading.upper() or "CYBER" in lighting.upper() else "#ff0055"
        
        char_labels = ", ".join(characters) if characters else "SUBJECT"

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 338" width="100%" height="100%">
  <defs>
    <linearGradient id="bgGrad-{panel_id}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_color}"/>
      <stop offset="100%" stop-color="#03050a"/>
    </linearGradient>
    <radialGradient id="neonGlow-{panel_id}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent_color}" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="{accent_color}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  
  <rect width="600" height="338" fill="url(#bgGrad-{panel_id})"/>
  <circle cx="300" cy="169" r="180" fill="url(#neonGlow-{panel_id})"/>
  
  <!-- Perspective Grid Lines -->
  <line x1="0" y1="338" x2="300" y2="170" stroke="{accent_color}" stroke-opacity="0.3" stroke-width="1.5"/>
  <line x1="600" y1="338" x2="300" y2="170" stroke="{accent_color}" stroke-opacity="0.3" stroke-width="1.5"/>
  <line x1="0" y1="200" x2="600" y2="200" stroke="{accent_color}" stroke-opacity="0.2" stroke-width="1"/>
  
  <!-- Silhouette Figure -->
  <path d="M 285 220 L 295 150 Q 300 135 305 150 L 315 220 Z" fill="#000000" opacity="0.85"/>
  <circle cx="300" cy="125" r="14" fill="{accent_color}" opacity="0.9"/>
  
  <!-- Cinema Frame Overlay -->
  <rect x="15" y="15" width="570" height="308" fill="none" stroke="{accent_color}" stroke-opacity="0.4" stroke-width="1" stroke-dasharray="8 4"/>
  <text x="30" y="45" fill="#ffffff" font-family="monospace" font-size="14" font-weight="bold">{panel_id} | {shot_type}</text>
  <text x="30" y="300" fill="{accent_color}" font-family="sans-serif" font-size="12">{heading}</text>
  <text x="570" y="300" text-anchor="end" fill="#8899ac" font-family="sans-serif" font-size="12">CAST: {char_labels}</text>
</svg>'''
        return svg
