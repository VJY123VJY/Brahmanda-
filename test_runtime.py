import uuid
from datetime import datetime, timezone
import json
from interfaces import TANTRA_InsightBridge

def generate_mock_event():
    return {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "provenance": {
            "source": "brahmanda_runtime",
            "author": "Player_Vishal",
            "session_id": "sess-9912"
        },
        "state_block": {
            "actor_id": "char_001",
            "position": {"x": 105.2, "y": -42.1, "z": 0.0},
            "action_type": "engage_combat"
        },
        "prana_signature": "cryptographic_hash_xyz789"
    }

def run_demonstration():
    print("--- STARTING END-TO-END PRODUCTION PROOF ---")
    bridge = TANTRA_InsightBridge()
    
    # Simulate Vishal's Gameplay Runtime emitting an event
    gameplay_event = generate_mock_event()
    print(f"\n[Brahmanda Runtime] Emitting Gameplay Event: {gameplay_event['event_id']}")
    
    # Pass to InsightBridge
    event_json = json.dumps(gameplay_event)
    response_json = bridge.consume_gameplay_event(event_json)
    
    # Simulate consuming the response back in Brahmanda
    response = json.loads(response_json)
    print("\n[Brahmanda Runtime] Received Capability Response:")
    print(json.dumps(response, indent=2))
    
    print("\n[Experiential Runtime] Applying environmental adaptation:", response["experiential_adaptation"]["environment_state"])
    print("[Combat Runtime] Applying combat adaptation:", response["combat_adaptation"]["encounter_type"])
    
    print("\n--- PRODUCTION PROOF COMPLETE ---")

if __name__ == "__main__":
    run_demonstration()
