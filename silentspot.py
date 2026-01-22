
import random
import time
from datetime import datetime

class SilentSpotSystem:
    def __init__(self, campus_name):
        self.campus = campus_name
        self.zones = {
            "Library_Floor_1": {"sensor_id": "SN-001", "capacity": 50},
            "Library_Floor_2": {"sensor_id": "SN-002", "capacity": 40},
            "Cafeteria_Quiet_Zone": {"sensor_id": "SN-003", "capacity": 20},
            "Engineering_Lab": {"sensor_id": "SN-004", "capacity": 15}
        }
        self.threshold_db = 45  # Max decibels for deep work

    def fetch_sensor_data(self):
        """
        Simulates API call to IoT microphones via MQTT protocol.
        Returns: Dictionary with real-time dB levels.
        """
        print(f"[{datetime.now().strftime('%H:%M:%S')}] 📡 Connecting to IoT Sensors...")
        time.sleep(1) # Simulating network latency
        
        # Mock data generation for demo purposes
        return {
            "Library_Floor_1": random.randint(55, 70),  # Usually noisy
            "Library_Floor_2": random.randint(30, 48),  # Quiet
            "Cafeteria_Quiet_Zone": random.randint(40, 60),
            "Engineering_Lab": random.randint(35, 50)
        }

    def analyze_best_spot(self, data):
        """
        Filters zones and returns the one with lowest noise and availability.
        """
        # Sort zones by noise level (ascending)
        sorted_zones = sorted(data.items(), key=lambda x: x[1])
        
        best_zone = sorted_zones[0][0]
        noise_level = sorted_zones[0][1]

        if noise_level < self.threshold_db:
            status = "✅ OPTIMAL"
        elif noise_level < 60:
            status = "⚠️ MODERATE"
        else:
            status = "❌ NOISY"

        return {
            "recommendation": best_zone,
            "noise_level": noise_level,
            "status": status
        }

# --- Main Execution Block ---
if __name__ == "__main__":
    app = SilentSpotSystem("University Main Campus")
    
    # Run simulation
    print("--- SilentSpot v1.2.4 Initializing ---")
    live_data = app.fetch_sensor_data()
    
    print("\n📊 Analyzing Audio Spectrum...")
    result = app.analyze_best_spot(live_data)
    
    print("\n" + "="*40)
    print(f"📍 BEST STUDY SPOT FOUND: {result['recommendation']}")
    print(f"🔊 Noise Level: {result['noise_level']} dB")
    print(f"ww Status: {result['status']}")
    print("="*40 + "\n")
  
