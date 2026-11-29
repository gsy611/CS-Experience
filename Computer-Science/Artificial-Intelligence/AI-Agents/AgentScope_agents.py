from agentscope.agent import AgentBase
from agentscope.message import Msg
from AgentScope_prompts import get_role_prompt
class PlayerAgent(AgentBase):
    def __init__(
        self,
        name,
        role,
        character,
        model,
        **kwargs
    ):
        super().__init__(
            name=name,
            **kwargs
        )
        self.name=name
        self.role=role
        self.character=character
        self.model=model
        self.sys_prompt=get_role_prompt(
            role,
            character
        )
        self.memory=[]
    def observe( #接受智能体发送的消息并保存到memory"""
        self,
        msg:Msg
    ):
        self.memory.append(msg)
    async def reply(#调用模型生成回复
        self,
        msg:Msg | None=None,
        structured_model=None
    ):
        response = await self.model(
            msg,
            structured_model=structured_model
        )
        return Msg(
            name=self.name,
            role="assistant",
            content=response
        )
  