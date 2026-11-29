"""LLM回答时必须按照什么格式返回结果"""
from typing import Optional
from pydantic import BaseModel, Field
class DiscussionModelCN(BaseModel):#用了这个结构化模型后，让程序可以容易理解处理
    """
    狼人讨论输出
    """
    reach_agreement: bool = Field(
        default=False,
        description="是否已经达成一致"#框架可以利用这些字段描述帮助模型理解这个字段到底应该填什么
    )
    confidence_level: int = Field(
        default=5,
        ge=1,
        le=10,
        description="推理可信度1-10"
    )
    key_evidence: Optional[str] = Field(
        default=None,
        description="支持观点的证据"
    )
class WerewolfKillModelCN(BaseModel):
    """狼人击杀目标。"""
    target_name: str = Field(
        description="今晚要击杀的玩家姓名"
    )   
class WitchActionModelCN(BaseModel):
    """
    女巫行动
    """
    use_antidote: bool = Field(
        description="是否使用解药"
    )
    use_poison: bool = Field(
        description="是否使用毒药"
    )
    target_name: Optional[str] = Field(
        default=None,
        description="毒杀目标"
    )
class VoteModelCN(BaseModel):
    target_name: str = Field(
        description="投票淘汰玩家"
    )