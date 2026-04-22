// Connect to broker
const client = mqtt.connect('wss://broker.hivemq.com:8884/mqtt')

// update status and subscribe to topics
client.on('connect', () => {
  document.getElementById('status').textContent = 'Connected'
  client.subscribe('safe-sleep-baby/light')
  client.subscribe('safe-sleep-baby/loudness')
  client.subscribe('safe-sleep-baby/temperature')
  client.subscribe('safe-sleep-baby/alerts')
})

client.on('message', (topic, message) => {
  const payload = message.toString()

  // Handle light data
  if (topic === 'safe-sleep-baby/light') {
    const value = payload.replace('LIGHT:', '').replace('lux', '')
    document.getElementById('light').textContent = value
  }

  // handle sound data
  if (topic === 'safe-sleep-baby/loudness') {
    const value = payload.replace('LOUDNESS:', '').replace('dB', '')
    document.getElementById('sound').textContent = value
  }

  // handle temprature data
  if (topic === 'safe-sleep-baby/temperature') {
    const value = payload.replace('TEMP:', '').replace('C', '')
    document.getElementById('temp').textContent = value
  }
  
  // handle alerts
  if (topic === 'safe-sleep-baby/alerts') {
    const box = document.getElementById('alert-box')
    box.textContent = payload
    box.style.display = 'block'
    setTimeout(() => { box.style.display = 'none' }, 8000)
  }
})