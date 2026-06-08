import { useState } from 'react'
import { runTask } from './api'
// Ignore missing type declarations for CSS imports in this simple frontend
// @ts-ignore
import './styles.css'

function App() {
  const [task, setTask] = useState('Write a launch strategy for a SaaS product')
  const [result, setResult] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const submit = async () => {
    setError(null)
    setLoading(true)
    setResult(null)

    try {
      const response = await runTask(task)
      setResult(JSON.stringify(response, null, 2))
    } catch (err) {
      setError('Could not reach backend. Check API or Docker Compose status.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <header>
        <h1>Multi-Agent Workflow Automation</h1>
        <p>Submit a multi-step task and let the planner, researcher, executor, and validator collaborate.</p>
      </header>

      <main>
        <textarea
          value={task}
          onChange={(event) => setTask(event.target.value)}
          aria-label="Task prompt"
        />
        <button onClick={submit} disabled={loading}>
          {loading ? 'Running pipeline…' : 'Execute Task'}
        </button>

        {/* {error && <div className="alert error">{error}</div>}
        {result && (
          <section className="result-box">
            <h2>Pipeline Output</h2>
            <pre>{result}</pre>
          </section>
        )} */}
      </main>
    </div>
  )
}

export default App
