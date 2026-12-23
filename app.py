from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from src.graphs.graph_builder import graph
from src.llm.groq import groq_llm
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

if langsmith_key := os.getenv('LANGCHAIN_API_KEY'):
    os.environ['LANGSMITH_API_KEY'] = langsmith_key
if groq_key := os.getenv('GROQ_API_KEY'):
    os.environ['GROQ_API_KEY'] = groq_key


class BlogRequest(BaseModel):
    topic: str


@app.get('/')
async def root():
    return {'status': 'running', 'docs': '/docs'}


@app.post('/blog')
async def create_blogs(payload: BlogRequest):
    topic = payload.topic.strip()
    if not topic:
        raise HTTPException(status_code=400, detail="topic is required")

    try:
        llm = groq_llm().get_llm()
        graph_builder = graph(llm)
        compiled_graph = graph_builder.setup_graph(usecase='topic')
        state = compiled_graph.invoke({'topic': topic})
        return {'Data': state}
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "0.0.0.0" if os.getenv("RENDER") or os.getenv("PORT") else "127.0.0.1")
    uvicorn.run(app, host=host, port=port)











