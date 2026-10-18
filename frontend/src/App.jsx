import { useState } from 'react'

function App() {
  const [message, setMessage] = useState('')
  const [goals, setGoals] = useState('sleep, hydration')
  const [reply, setReply] = useState('')
  const [loading, setLoading] = useState(false)

  const sendMessage = async () => {
    if (!message.trim()) return

    setLoading(true)

    try {
      const response = await fetch('http://localhost:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message,
          goals: goals.split(',').map((goal) => goal.trim()).filter(Boolean),
          context: { source: 'frontend-demo' },
        }),
      })

      if (!response.ok) {
        throw new Error('Network response was not ok')
      }

      const data = await response.json()
      setReply(data.reply)
    } catch (error) {
      setReply(
        'The backend is not running yet. Start the FastAPI server and then try again. ' +
          error.message,
      )
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <div className="panel">
        <h1>AI Health Coach</h1>
        <p className="subtitle">MVP conversation and wellness coaching demo</p>

        <label htmlFor="goals">Goals</label>
        <input
          id="goals"
          value={goals}
          onChange={(e) => setGoals(e.target.value)}
          placeholder="sleep, hydration, exercise"
        />

        <label htmlFor="message">Your message</label>
        <textarea
          id="message"
          rows={6}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Ask about sleep, recovery, nutrition, or daily wellness habits..."
        />

        <button onClick={sendMessage} disabled={loading}>
          {loading ? 'Sending...' : 'Ask the coach'}
        </button>

        <div className="reply-box">
          <h2>Coach response</h2>
          <p>{reply || 'Your response will appear here.'}</p>
        </div>
      </div>
    </div>
  )
}

export default App
