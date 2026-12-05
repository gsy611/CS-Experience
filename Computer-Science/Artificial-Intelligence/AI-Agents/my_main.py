from dotenv import load_dotenv
from my_llm import MyLLM
load_dotenv()
# 实例化我们重写的客户端,并指定provider
llm=MyLLM(provider="modelscope")
message=[{"role":"user","CONTENT":"你好,请介绍一下自己"}]
# 发起调用,think等方法都已从父类继承,无需重写
response_stream=llm.think(messages)
print("ModelScope Response:")
for chunk in response_stream:
    pass