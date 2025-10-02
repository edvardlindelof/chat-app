import React from 'react';
import Chat from './Chat';
import { ChatEvent } from './Events';

function StreamRenderer() {
  const [content, setContent] = React.useState([]);

  const fetchStream = async () => {
    const response = await fetch('/api/json-stream', { method: 'POST' });
    const reader = response.body.getReader();
    const decoder = new TextDecoder();

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      const chatEvent: ChatEvent = JSON.parse(decoder.decode(value));
      switch (chatEvent.event.type) {
        case "event":
          setContent(prev => [...prev, chatEvent.event]);
          break;
        default:
          console.warn("Unknown event type:", chatEvent);
      }
    }
  };

  return (
    <div>
      <button onClick={fetchStream}>Start Stream</button>
      <div>
      {content.map((x) => (
        <div>{JSON.stringify(x)}<br/></div>
      ))}
      </div>
    </div>
  );
}

function App() {
  return (
    <div>
      <StreamRenderer />
      <Chat />
    </div>
  );
}

export default App;
