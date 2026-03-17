from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import database  # твой файл
import neural_network  # твой файл

app = FastAPI()

class UserRequest(BaseModel):
    user_id: str
    message: str
    is_panic: bool = False

@app.post("/chat")
async def chat_with_ai(request: UserRequest):
    # 1. Сохраняем сообщение в базу через твой database.py
    database.save_message(request.user_id, request.message)
    
    # 2. Логика выбора модели (o3 для стратегии, Claude для паники)
    if request.is_panic:
        # Здесь мы имитируем вызов Claude 4.5 Thinking для успокоения
        response = neural_network.get_crisis_support(request.message)
    else:
        # Здесь OpenAI o3 для анализа прогресса
        response = neural_network.get_strategy_response(request.message)
    
    return {"status": "success", "response": response}

@app.get("/stats/{user_id}")
async def get_stats(user_id: str):
    return database.get_user_stats(user_id)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
