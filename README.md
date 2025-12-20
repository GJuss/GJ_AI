Gomez, Justin L. | Latonero, Kenneth A. | Mandane, Ivan Cris B. | Bania, Lorence - BSIT3A 

install ollama and pull gemma3:1b 

-- ollama pull gemma3:1b

make a Modelfile

-- ollama create gj-gemma-local -f Modelfile

install dependencies on python

-- pip install fastapi uvicorn requests

then run the backend server

-- python -m uvicorn server:app --reload --port 3000

if have an issue try 

-- ollama serve 

then run again the server.py 

-- python -m uvicorn server:app --reload --port 3000

Good day Sir Jayson I’m going to explain our program. This program is a local AI chat application, which is kind of like ChatGPT, but the difference is that it runs only on our own computer.

So, this program has three main parts. The first part is the website, where the user types messages and sees the replies. The second part is the server, which is made using Python and FastAPI. And the third part is the AI model, which is running locally using Ollama. Because of this setup, the program does not need the internet to generate answers, and it also does not use any API keys.

Starting with the website, when you open it, you will see a chat interface. On the left side, there is a sidebar where past chats are shown, and there is also a button for creating a new chat. On the right side is the main chat area where messages appear. At the bottom, there is a text box where the user can type their question or message.

When the user types a message and presses Enter, the message appears on the screen right away. After that, the website sends the message to the server. It also sends the previous messages so the AI can understand the whole conversation, not just one question.

This program also saves chat history. The chats are saved in the browser using localStorage. So even if the page is refreshed or the browser is closed, the chat history is still there. When the user clicks a previous chat in the sidebar, the conversation shows again and can be continued.

Next is the server part. The server is made using FastAPI, and it receives the messages from the website through an endpoint called /api/chat. We allowed the browser to access the server using CORS, so there are no connection issues.

After the server receives the messages, it sends them to the local AI model using Ollama. The AI model we used is called gj-gemma-local. Since the model is running locally, all the processing happens on the same machine, which helps with privacy and offline usage.

One important feature of this program is streaming. Instead of waiting for the full answer, the AI sends its response little by little. The server passes these parts to the website, and the website displays them while the AI is still thinking. This makes it look like the AI is typing in real time, similar to ChatGPT.

On the website side, JavaScript listens to the response from the server and keeps adding the text until the AI finishes replying. This makes the conversation feel more natural and interactive.

So, in simple terms, the flow is like this: the user types a message, the website sends it to the server, the server sends it to the local AI, the AI creates a response, and the response is shown on the screen while it is being generated.

To summarize, this project shows how a complete AI chat system works using a website, a server, and a local AI model. It may look simple, but it already demonstrates how AI, servers, and websites work together. Thank you
