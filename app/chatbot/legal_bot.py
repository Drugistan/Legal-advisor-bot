from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser
from .prompts import LEGAL_ADVISOR_PROMPT
from .intent_loader import load_intents
from app.core.config import GEMINI_API_KEY



class LegalAdvisorChatbot:
    def __init__(self, model_name="gemini-2.5-flash-lite", temperature=0.5):
        self.model = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=GEMINI_API_KEY,
            temperature=temperature
        )
        self.dynamic_intents = load_intents()
        self.intent_labels_str = ", ".join(self.dynamic_intents)
        prompt_text = LEGAL_ADVISOR_PROMPT.format(intent_labels=self.intent_labels_str, question="{question}")
        self.prompt_template = ChatPromptTemplate.from_template(prompt_text)
        self.chain = RunnableSequence(self.prompt_template | self.model | StrOutputParser())

    def ask(self, question: str):
        return self.chain.invoke({"question": question})
