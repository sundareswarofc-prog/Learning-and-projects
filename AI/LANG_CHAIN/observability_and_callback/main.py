from langchain_core.callbacks import BaseCallbackHandler
from langchain_openai import ChatOpenAI
import time
from dotenv import load_dotenv
from langchain_community.callbacks.manager import get_openai_callback

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)
class MyCallback(BaseCallbackHandler):

    def on_llm_start(self, serialized, prompts, **kwargs):
        self.start_time=time.perf_counter()
        # print(prompts,"prompts",serialized,"------------",kwargs)  
        # serialized holds the model name, 

    def on_llm_end(self, response, **kwargs):
        self.duration=time.perf_counter()-self.start_time
        # print(self.duration,response)

    def on_llm_error(self, error, **kwargs):
        print("LLM error:", error)
        
callback = MyCallback()
        
reponse=llm.invoke(
    "Explain python decorators",
    config={
        "callbacks":[callback]
    }
)

# with get_openai_callback() as c:
#     reponse=llm.invoke("Explain python decorators")
    # print("Total cost:", c.total_cost)


# to get the token usage
# print(reponse.usage_metadata)

print(reponse.content)