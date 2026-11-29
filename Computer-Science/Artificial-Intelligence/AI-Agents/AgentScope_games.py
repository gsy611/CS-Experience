from agentscope.pipeline import MsgHub,fanout_pipeline
from AgentScope_models import (
    DiscussionModelCN,
    WerewolfKillModelCN,#狼人投票
)
MAX_DISCUSSION_ROUND=2
def format_player_list(players):
    """格式化存活玩家列表"""
    return ",".join(player.name for player in players )
class WerewolfGame:
    def __init__(
        self,
        players,
        moderator
    ):
        self.players=players
        self.moderator=moderator
        self.werewolves=[#从所有玩家players中找出角色是狼人的玩家
            p for p in players
            if p.role=="狼人"
        ]
        self.alive_players=players
    async def werewolf_phase(self):
        """狼人阶段-展示消息驱动的协作模式"""
        if len(self.werewolves)==0:
            return None
        #通过消息中心建立狼人专属通信频道
        async with MsgHub(
            self.werewolves,
            enable_auto_broadcast=True,#agent在这个MsgHub中发送的消息会自动广播给频道里的其他agent
            announcement=await self.moderator.announce(#await表示等一个异步操作完成再继续往下执行
            f"狼人请讨论今晚击杀目标。存活玩家:{format_player_list(self.alive_players)}"),
        )as werewolves_hub:#把创建出来的MsgHub对象命名为werewolves_hub
            #1.狼人讨论阶段
            for _ in range(MAX_DISCUSSION_ROUND):
                for wolf in self.werewolves:
                    await wolf(structured_model=DiscussionModelCN)
            werewolves_hub.set_auto_broadcast(False)
            #2.投票阶段：收集并统计狼人的击杀策略
            kill_votes=await fanout_pipeline(#fanout可以理解成一份任务分发给多个agent
                self.werewolves,
                msg=await self.moderator.announce("请选择击杀目标"),
                structured_model=WerewolfKillModelCN,
                enable_gather=False,
            )
            return kill_votes