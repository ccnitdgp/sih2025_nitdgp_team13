#!/usr/bin/env python3
"""Update unified.json based on manual parking configuration"""
import json
from pathlib import Path

# Load configuration
config_path = Path(__file__).parent / "data" / "parking_config.json"
with open(config_path, "r") as f:
    config = json.load(f)

# Load unified.json
unified_path = Path(__file__).parent / "storage" / "unified.json"
with open(unified_path, "r") as f:
    data = json.load(f)

# Update train positions based on config
for train in data["trains"]:
    train_id = train["id"]
    
    # Check if in initial parked
    parked = next((t for t in config["initial_parked_trains"] if t["train_id"] == train_id), None)
    if parked:
        train["current_position"] = f"{parked['track']}-{parked['slot']}"
        train["status"] = "parking"
        continue
    
    # Check if in IBL
    ibl = next((t for t in config["ibl_trains"] if t["train_id"] == train_id), None)
    if ibl:
        train["current_position"] = f"{ibl['bay']}-1"
        train["status"] = "maintenance"
        continue
    
    # Otherwise, it's incoming (Main Line)
    train["current_position"] = None
    train["status"] = "out_for_duty"

# Save updated data
with open(unified_path, "w") as f:
    json.dump(data, f, indent=2)

print("✅ Updated unified.json with manual parking configuration")
print(f"   - {len(config['initial_parked_trains'])} trains parked")
print(f"   - {len(config['ibl_trains'])} trains in IBL")
print(f"   - {len(config['incoming_trains_assignments'])} trains incoming")
