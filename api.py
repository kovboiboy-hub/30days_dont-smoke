from fastapi import FastAPI
from pydantic import BaseModel
from neural_network import NeuralNetwork
import uvicorn

app = FastAPI()
nn = NeuralNetwork()

# Модель данных, которую пришлет Android
class UserInfo(BaseModel):
    name: str
    cigarettes: int
    start_date: str

@app.post("/get_advice")
async def get_ai_advice(user: UserInfo):
    # Имитируем данные из базы (id, name, cigs, date)
    mock_user_data = (1, user.name, user.cigarettes, user.start_date)
    advice = nn.get_advice(mock_user_data)
    return {"advice": advice}

if __name__ == "__main__":
    # Запуск сервера на твоем компе
    uvicorn.run(app, host="0.0.0.0", port=8000)
