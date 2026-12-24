
import yaml
from alert import trigger_alert


class ThresholdChecker:
    def __init__(self, config_path='settings.yaml'):
        try:
            with open(config_path, 'r') as file:
                self.config = yaml.safe_load(file)

            self.limits = self.config['thresholds']
            self.strike_limit = self.config['strike_limit']

        except Exception as e:
            print(f"CRITICAL ERROR: Could not load configuration: {e}")
            raise

        self.strike_counts = {
            "temperature": 0,
            "light": 0,
            "loudness": 0
        }

        self.alert_active = {
            "temperature": False,
            "light": False,
            "loudness": False
        }

    def parse_payload(self, payload):
        try:
            raw_val = payload.split(':')[1]
            clean_val = ''.join(
                c for c in raw_val if c.isdigit() or c in ['.', '-']
            )
            return float(clean_val)

        except (IndexError, ValueError):
            print(f"Data Warning: Received malformed payload: {payload}")
            return None

    def check_thresholds(self, topic, payload):
        val = self.parse_payload(payload)

        if val is None:
            return

        sensor_type = None
        is_bad = False

        if "temperature" in topic:
            sensor_type = "temperature"
            if (
                val < self.limits['temperature']['min']
                or val > self.limits['temperature']['max']
            ):
                is_bad = True

        elif "light" in topic:
            sensor_type = "light"
            if val > self.limits['light']['max']:
                is_bad = True

        elif "loudness" in topic:
            sensor_type = "loudness"
            if val > self.limits['loudness']['max']:
                is_bad = True

        if sensor_type:
            if is_bad:
                self.strike_counts[sensor_type] += 1

                if (
                    self.strike_counts[sensor_type] >= self.strike_limit
                    and not self.alert_active[sensor_type]
                ):
                    trigger_alert(sensor_type, val)
                    self.alert_active[sensor_type] = True

            else:
                self.strike_counts[sensor_type] = 0
                self.alert_active[sensor_type] = False
