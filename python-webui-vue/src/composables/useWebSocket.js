import { ref, onMounted, onUnmounted } from 'vue'

export function useWebSocket(url = 'ws://localhost:8765') {
  const jsonData = ref(null)
  const textData = ref(null)
  const numberData = ref(null)
  const imageData = ref(null)
  const logs = ref([])
  const connected = ref(false)

  let ws = null
  let reconnectTimer = null
  const MAX_LOGS = 200

  function connect() {
    ws = new WebSocket(url)

    ws.onopen = () => {
      connected.value = true
    }

    ws.onclose = () => {
      connected.value = false
      reconnectTimer = setTimeout(connect, 2000)
    }

    ws.onerror = () => {
      ws.close()
    }

    ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(event.data)

        if (msg.type === 'data') {
          const p = msg.payload
          jsonData.value = p.json_data
          textData.value = p.text_data
          numberData.value = p.number_data
          imageData.value = p.image_data
        } else if (msg.type === 'log') {
          logs.value.push(msg.payload)
          if (logs.value.length > MAX_LOGS) {
            logs.value = logs.value.slice(-MAX_LOGS)
          }
        }
      } catch (e) {
        console.error('Failed to parse WebSocket message:', e)
      }
    }
  }

  function disconnect() {
    if (reconnectTimer) {
      clearTimeout(reconnectTimer)
      reconnectTimer = null
    }
    if (ws) {
      ws.close()
      ws = null
    }
  }

  onMounted(() => {
    connect()
  })

  onUnmounted(() => {
    disconnect()
  })

  return {
    jsonData,
    textData,
    numberData,
    imageData,
    logs,
    connected,
  }
}
