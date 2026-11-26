import os
from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.output_parsers import StrOutputParser
import os 
from dotenv import load_dotenv 

load_dotenv()


#for model in ChatNVIDIA.get_available_models():
   # print(model.id)


# 2. Initialize ChatNVIDIA with your exact parameters
llm = ChatNVIDIA(
    model="nvidia/nemotron-3.5-lightning-30b-a3b",
    api_key=os.getenv("NIVIDIA_API_KEY"),
    temperature=0.5,
    top_p=1,
    max_completion_tokens=1024,
)


# 3. Chain with StrOutputParser to get clean text chunks
chain = llm | StrOutputParser()

# 4. Stream the response
for chunk in chain.stream("What is llm inference?"):
    print(chunk, end="", flush=True)
