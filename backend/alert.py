# store current alerts as a dictionary to the list current_alerts so that frontend can pick up the data
current_alerts = []

def trigger_alert(topic, value):
    alert = {
        "sensor": topic,        # this can be temperature, light, sound
        "value": value,
        "message": f"{topic} is out of range: {value}"
    }
    current_alerts.append(alert)
    print(f"ALERT: {alert['message']}")

# this is a text example, when needed, open it. 
"""
if __name__ == "__main__":
    # Example usage
    trigger_alert("temperature", 30)
    trigger_alert("light", 800)
    print(current_alerts)
"""