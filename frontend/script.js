// Connect to broker
const client = mqtt.connect('wss://broker.hivemq.com:8884/mqtt')

// Subscribes to topics once it's connected
client.on('connect', () => {
  document.getElementById('status').textContent = 'Connected'
  client.subscribe('baby/sensors')
  client.subscribe('baby/alerts')
})

// Updates sensor values
client.on('message', (topic, message) => {
  if (topic === 'baby/sensors') {
    const data = JSON.parse(message.toString())
    document.getElementById('temp').textContent     = data.temp
    document.getElementById('humidity').textContent = data.humidity
    document.getElementById('sound').textContent    = data.sound
    document.getElementById('light').textContent    = data.light
    document.getElementById('motion').textContent   = data.motion === 1 ? 'Detected' : 'None'
  }

// Shows alert
  if (topic === 'baby/alerts') {
    const box = document.getElementById('alert-box')
    box.textContent = message.toString()
    box.style.display = 'block'
    setTimeout(() => { box.style.display = 'none' }, 8000)
  }
})