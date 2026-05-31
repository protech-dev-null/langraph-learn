from langchain_openai import ChatOpenAI

from src.llm.llm_types import OpenAIModel
from src.settings import Settings

setitngs = Settings()

llm_openai = ChatOpenAI(
    model=OpenAIModel.gpt_55.value,
    base_url=setitngs.PROXY_API_BASE_URL,
    temperature=0,
    api_key=setitngs.PROXY_API_KEY,
)

if __name__ == "__main__":
    result = llm_openai.invoke('how are you')
    print(result.content)
