import asyncio#python 自带的异步编成库
from AgentScope_agents import PlayerAgent
from AgentScope_games import WerewolfGame
async def main():#定义
    wolf1 = PlayerAgent(
        name="曹操",
        role="狼人",
        character="曹操"
    )

    wolf2 = PlayerAgent(
        name="司马懿",
        role="狼人",
        character="司马懿"
    )

    game = WerewolfGame(
        players=[
            wolf1,
            wolf2
        ],
        moderator=None
    )
    result = await game.werewolf_phase()
    print(result)

if __name__=="__main__":

    asyncio.run(main())#启动