import yaml
# Importing the trigger_alert logic
from alert import trigger_alert 

class ThresholdChecker:
    def __init__(self, config_path='settings.yaml'):
        """
        Initializes the checker by loading settings and setting up strike counters.
        """
        try:
            with open(config_path, 'r') as file:
                self.config = yaml.safe_load(file)
            
            # maps YAML to internal variables
            self.limits = self.config['thresholds']
            self.strike_limit = self.config['strike_limit']
        except Exception as e:
            print(f"CRITICAL ERROR: Could not load configuration: {e}")
            raise

        # start the strike counter from 0 for each
        # These keys must match the logic in evaluate_reading
        self.strike_counts = {
            "temperature": 0,
            "light": 0,
            "loudness": 0
        }

    def parse_payload(self, payload):
        """
        Extracts the number from string ex: "TEMP:22.50C".
        """
        try:
            # Get the part after the colon
            # Ex: "TEMP:22.50C" -> "22.50C"
            raw_val = payload.split(':')[1]
            
            # only numbers, decimals, and minus signs
            clean_val = ''.join(c for c in raw_val if c.isdigit() or c in ['.', '-'])
            
            return float(clean_val)
        except (IndexError, ValueError):
            print(f"Data Warning: Received malformed payload: {payload}")
            return None

    def check_thresholds(self, topic, payload):
        """
        This part parses data, checks thresholds, and manages strikes.
        """
        val = self.parse_payload(payload)
        if val is None:
            return

        sensor_type = None
        is_bad = False

        # --- Threshold Validation Logic ---
        # We use 'in topic' to identify the sensor based on the MQTT topic string
        if "temperature" in topic:
            sensor_type = "temperature"
            if val < self.limits['temperature']['min'] or val > self.limits['temperature']['max']:
                is_bad = True

        elif "light" in topic:
            sensor_type = "light"
            if val > self.limits['light']['max']:
                is_bad = True

        elif "loudness" in topic:
            sensor_type = "loudness"
            if val > self.limits['loudness']['max']:
                is_bad = True

        # --- Strike Trigger Alert Logic---
        if sensor_type:
            if is_bad:
                self.strike_counts[sensor_type] += 1
                #print(f"ALERT PENDING: {sensor_type} is out of range ({val}). "
                #      f"Strike {self.strike_counts[sensor_type]}/{self.strike_limit}")
                
                # Only call trigger_alert when the strike limit is exactly reached
                if self.strike_counts[sensor_type] >= self.strike_limit:
                    trigger_alert(sensor_type, val)
                #else:
                    # Reset strikes if we get a single 'good' reading
                #    if self.strike_counts[sensor_type] > 0:
                #        print(f"RESOLVED: {sensor_type} returned to safe range. Resetting strikes.")
                #    self.strike_counts[sensor_type] = 0