const API_BASE_URL = 'http://127.0.0.1:8000';

export async function sendMessage(userId, message, sessionId = null) {
  const response = await fetch(`${API_BASE_URL}/chat/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      user_id: userId,
      message: message,
      session_id: sessionId,
    }),
  });

  if (!response.ok) {
    throw new Error('Failed to send message');
  }

  return response.json();
}

export async function storeMemory(userId, key, value) {
  const response = await fetch(
    `${API_BASE_URL}/chat/memory?user_id=${userId}&key=${key}&value=${value}`,
    {
      method: 'POST',
    }
  );

  if (!response.ok) {
    throw new Error('Failed to store memory');
  }

  return response.json();
}

export async function checkHealth() {
  const response = await fetch(`${API_BASE_URL}/health`);
  return response.json();
}
