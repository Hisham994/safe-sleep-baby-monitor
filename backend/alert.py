from data_storage_json import save_to_json, load_from_json

def trigger_alert(topic, value):
    alert = {
        "sensor": topic,        # this can be temperature, light, sound
        "value": value,
        "message": f"{topic} is out of range: {value}"
    }
    current_alerts = load_from_json()  # Load existing alerts
    current_alerts.append(alert)
    save_to_json(current_alerts) 
    print(f"ALERT: {alert['message']}")

