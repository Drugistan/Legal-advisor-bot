from fastapi import APIRouter
from app.chatbot.legal_bot import LegalAdvisorChatbot
from app.models.schema import UserQuery

router = APIRouter()

@router.get("/legal/advisor")
def legal_advisor(data: UserQuery):
    bot = LegalAdvisorChatbot()
    response = bot.ask(data.question)
    return {
        "status": "success",
        "response": response
    }


