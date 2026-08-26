import json
from typing import List, Dict, Any

class LogisticsAgent:
    """Agentic Cinema: Production Logistics & Shot Scheduler Agent.
    Generates studio call sheets, camera shot lists, crew manifests, estimated budget,
    and formats operational metrics for partner tools (ClickHouse / Grafana / Replit).
    """
    def __init__(self):
        self.name = "Production Logistics Agent"
        self.role = "Line Producer & First Assistant Director (1st AD)"

    def run(self, parsed_script: Dict[str, Any], storyboard_data: Dict[str, Any]) -> Dict[str, Any]:
        logs = [f"[{self.name}] Initiating production schedule, call sheet & budget calculations..."]
        scenes = parsed_script.get("scenes", [])
        characters = parsed_script.get("characters", ["KAI", "LINDA"])
        panels = storyboard_data.get("panels", [])

        # Call Sheet Generation
        call_sheet = {
            "project_title": parsed_script.get("title", "NEON ECHOES"),
            "shoot_day": "DAY 1 OF 3",
            "date": "2026-09-01",
            "call_time": "06:00 AM",
            "sunrise": "06:14 AM",
            "sunset": "07:45 PM",
            "location_basecamp": "Neo-Tokyo Backlot Studio 4, Runway Strip B",
            "weather_forecast": "Heavy artificial rain, 18°C, low wind",
            "nearest_hospital": "St. Jude Emergency Center, Gate 3",
            "cast_call": [
                {"character": char, "actor": f"Cast Lead ({char})", "call_time": "06:30 AM", "makeup": "07:00 AM", "set_ready": "08:00 AM"}
                for char in characters
            ],
            "crew_departments": [
                {"department": "Camera & Electrical", "head": "Chief DP", "call_time": "05:30 AM", "notes": "Set up 24mm anamorphic lens on RED V-Raptor rig."},
                {"department": "Special Effects (VFX)", "head": "VFX Lead", "call_time": "06:00 AM", "notes": "Prepare rain machine, high-pressure fog & neon strobe units."},
                {"department": "Stunts & Armory", "head": "Stunt Coordinator", "call_time": "06:15 AM", "notes": "Mag-Lev bike precision harness check."}
            ]
        }

        # Shot List Table
        shot_list = []
        for idx, panel in enumerate(panels):
            shot_list.append({
                "shot_id": f"SHT-{idx+1:03d}",
                "scene": panel["scene_number"],
                "shot_type": panel["shot_type"],
                "camera_rig": "Steadicam / Drone" if "TRACKING" in panel["shot_type"] else "Tripod / Crane",
                "lens": panel["lens"],
                "cast_involved": ", ".join(panel["characters"]),
                "est_takes": 3,
                "duration_sec": 30
            })

        # Budget Estimator
        budget_breakdown = {
            "cast_fees": len(characters) * 3500,
            "location_permits": 5000,
            "equipment_rental": 8500,
            "vfx_and_post": 12000,
            "catering_and_logistics": 2500,
            "contingency_fund": 3000,
            "currency": "USD"
        }
        budget_breakdown["total_estimated_budget"] = sum(v for k, v in budget_breakdown.items() if isinstance(v, (int, float)))

        # Partner MCP telemetry metrics (ClickHouse / Grafana)
        mcp_telemetry = {
            "partner_integrations": ["ClickHouse DB", "Grafana Dashboards", "Replit Agent Hooks"],
            "pipeline_metrics": {
                "total_scenes_processed": len(scenes),
                "total_shots_planned": len(shot_list),
                "estimated_shooting_days": 3,
                "budget_burn_rate_per_day": round(budget_breakdown["total_estimated_budget"] / 3, 2),
                "risk_factor_score": "LOW (0.18)"
            }
        }

        logs.append(f"[{self.name}] Call sheet generated. Calculated total budget: ${budget_breakdown['total_estimated_budget']:,} USD across {len(shot_list)} shots.")
        return {
            "data": {
                "call_sheet": call_sheet,
                "shot_list": shot_list,
                "budget": budget_breakdown,
                "mcp_telemetry": mcp_telemetry
            },
            "logs": logs
        }
