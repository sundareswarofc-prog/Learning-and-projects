
import { useState } from "react";

function Chat() {
  const [message, setMessage] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);
  const [threadId] = useState(() => {
  let id = localStorage.getItem("thread_id");

  if (!id) {
    id = crypto.randomUUID();
    localStorage.setItem("thread_id", id);
  }

  return id;
});

  async function sendMessage() {
    if (!message.trim()) return;

    setAnswer("");
    setMessage(" ")
    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/chat/stream",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            message: message,
            thread_id:threadId
          })
        }
      );

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const reader = response.body.getReader(); 
    //   get a reader to read the response body incrementally

      const decoder = new TextDecoder();
    //   The backend sends bytes. TextDecoder converts those bytes into readable text.

      let buffer = "";

      while (true) {
        const { value, done } = await reader.read();

        if (done) break;

        buffer += decoder.decode(value, {
          stream: true
        });

        const events = buffer.split("\n\n");

        buffer = events.pop() ?? "";

        for (const event of events) {
          if (!event.startsWith("data: ")) continue;

          const data = event.slice(6);

          if (data === "[DONE]") return;

          const parsed = JSON.parse(data);

          setAnswer(previous => previous + parsed.content);
        }
      }

    } catch (error) {
      console.error(error);
      setAnswer("Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <h2>LangGraph Chatbot</h2>

      <input
        type="text"
        value={message}
        onChange={e => setMessage(e.target.value)}
        placeholder="Ask something..."
      />

      <button
        onClick={sendMessage}
        disabled={loading}
      >
        {loading ? "Generating..." : "Send"}
      </button>

      <div>
        <h3>Assistant:</h3>
        <p>{answer}</p>
      </div>
    </div>
  );
}

export default Chat;
