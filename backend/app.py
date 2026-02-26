from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from services.retrieval_service import load_documents, retrieve
from services.llm_service import generate_response

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI()

# Enable CORS (important for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session storage
sessions = {}

# Load documents once at startup
load_documents()


# Root endpoint
@app.get("/")
def home():
    return {"message": "RAG Assistant is running 🚀"}


# Request model
class ChatRequest(BaseModel):
    sessionId: str
    message: str


# Chat endpoint
@app.post("/api/chat")
def chat(request: ChatRequest):

    # Get session history
    history = sessions.get(request.sessionId, [])

    # Retrieve relevant chunks
    retrieved_chunks = retrieve(request.message)

    # If documents found → use them as context
    if retrieved_chunks:
        context = "\n\n".join([chunk["text"] for chunk in retrieved_chunks])
        source_type = "RAG"
    else:
        # No documents found → fallback to general knowledge
        context = ""
        source_type = "LLM"

    # Generate response
    reply, tokens = generate_response(context, history, request.message)

    # Save conversation
    history.append({"role": "user", "content": request.message})
    history.append({"role": "assistant", "content": reply})
    sessions[request.sessionId] = history

    return {
        "reply": reply,
        "tokensUsed": tokens,
        "retrievedChunks": len(retrieved_chunks),
        "source": source_type
    }