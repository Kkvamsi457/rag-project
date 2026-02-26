import { useState, useEffect } from "react";

function App() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);
  const [loading, setLoading] = useState(false);
  const [sessionId, setSessionId] = useState("");

  // Generate session ID once
  useEffect(() => {
    let storedSession = localStorage.getItem("sessionId");

    if (!storedSession) {
      storedSession = Math.random().toString(36).substring(2);
      localStorage.setItem("sessionId", storedSession);
    }

    setSessionId(storedSession);
  }, []);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const userMessage = { role: "user", content: message };
    setChat((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          sessionId: sessionId, // ✅ REQUIRED
          message: message, // ✅ REQUIRED
        }),
      });

      const data = await response.json();

      const botMessage = {
        role: "assistant",
        content: data.reply,
      };

      setChat((prev) => [...prev, botMessage]);
    } catch (error) {
      console.error("Error:", error);
      alert("Backend connection failed!");
    }

    setMessage("");
    setLoading(false);
  };

  return (
    <div style={styles.container}>
      <h2>GenAI RAG Assistant</h2>

      <div style={styles.chatBox}>
        {chat.map((msg, index) => (
          <div
            key={index}
            style={{
              ...styles.message,
              alignSelf: msg.role === "user" ? "flex-end" : "flex-start",
              backgroundColor: msg.role === "user" ? "#4CAF50" : "#333",
            }}
          >
            {msg.content}
          </div>
        ))}

        {loading && <div style={styles.loading}>Typing...</div>}
      </div>

      <div style={styles.inputContainer}>
        <input
          style={styles.input}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Ask something..."
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
        />
        <button style={styles.button} onClick={sendMessage}>
          Send
        </button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    height: "100vh",
    display: "flex",
    flexDirection: "column",
    padding: "20px",
    backgroundColor: "#121212",
    color: "white",
  },
  chatBox: {
    flex: 1,
    display: "flex",
    flexDirection: "column",
    gap: "10px",
    overflowY: "auto",
    marginBottom: "20px",
  },
  message: {
    padding: "10px 15px",
    borderRadius: "10px",
    maxWidth: "60%",
  },
  inputContainer: {
    display: "flex",
    gap: "10px",
  },
  input: {
    flex: 1,
    padding: "10px",
    borderRadius: "8px",
    border: "none",
  },
  button: {
    padding: "10px 20px",
    borderRadius: "8px",
    border: "none",
    backgroundColor: "#4CAF50",
    color: "white",
    cursor: "pointer",
  },
  loading: {
    fontStyle: "italic",
    opacity: 0.7,
  },
};

export default App;
