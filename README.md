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
