const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api/v1'

export async function runTask(task: string) {
  const response = await fetch(`${API_BASE_URL}/task`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ task }),
  })

  if (!response.ok) {
    throw new Error('Task execution failed')
  }

  return response.json()
}
