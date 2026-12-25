/**
 * Frontend JS — calls our FastAPI backend
 */
const chatContainer = document.getElementById("chat-container");
const msgInput = document.getElementById("msg-input");
const sendBtn = document.getElementById("send-btn");

// Chat history to send for context
let history = [];

function addMessage(role, content) {
  const div = document.createElement("div");
  div.className = `message ${role}`;
  div.textContent = content;
  chatContainer.appendChild(div);
  chatContainer.scrollTop = chatContainer.scrollHeight;
}

function setLoading(loading) {
  sendBtn.disabled = loading;
  if (loading) {
    const div = document.createElement("div");
    div.className = "message assistant typing";
    div.id = "typing-indicator";
    div.textContent = "Thinking...";
    chatContainer.appendChild(div);
    chatContainer.scrollTop = chatContainer.scrollHeight;
  } else {
    const el = document.getElementById("typing-indicator");
    if (el) el.remove();
  }
}

async function sendMessage() {
  const text = msgInput.value.trim();
  if (!text) return;

  addMessage("user", text);
  msgInput.value = "";
  setLoading(true);

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text, history }),
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || "Request failed");
    }

    const data = await res.json();
    addMessage("assistant", data.reply);

    // Update history for context
    history.push({ role: "user", content: text });
    history.push({ role: "assistant", content: data.reply });

    // Keep last 10 messages to avoid token limits
    if (history.length > 20) history = history.slice(-20);
  } catch (err) {
    addMessage("error", `Error: ${err.message}`);
  } finally {
    setLoading(false);
  }
}

// Event listeners
sendBtn.addEventListener("click", sendMessage);
msgInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});
