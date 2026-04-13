from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.models.schemas import ChatRequest
from app.services.llm_service import stream_response
from app.services.memory_service import memory_store
from app.services.logger import log_interaction

router = APIRouter()


@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
    session_id = request.session_id
    history = memory_store.get_history(session_id)

    def generate():
        full_response = ""

        try:
            for token in stream_response(request.message, history):
                full_response += token
                yield token

            # Save after success
            memory_store.add_message(session_id, "user", request.message)
            memory_store.add_message(session_id, "assistant", full_response)

            log_interaction(session_id, request.message, full_response)

        except Exception:
            yield "⚠️ Internal server error."

    return StreamingResponse(generate(), media_type="text/plain")