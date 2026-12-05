#Config 类的职责是将代码中硬编码配置参数集中起来,并支持从环境变量中读取。
import os
from typing import Optional,Dict,Any
from pydantic import BaseModel
class config(BaseModel):
    #LLM配置
    default_model:str="gpt-3.5-turbo"
    default_provider:str="openai"
    temperature:float=0.7
    max_tokens:Optional[int]=None
    #系统配置
    debug:bool=False
    log_level:str="INFO"
    max_history_length:int=100
    @classmethod
    def from_env(cls) ->"config":
        """从环境变量创建配置"""
        return cls(
            debug=os.getenv("DEBUG", "false").lower() == "true",
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            temperature=float(os.getenv("TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else
None,
        )
    def to_dict(self) -> Dict[str,Any]:
        return self.dict()
