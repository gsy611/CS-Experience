def get_role_prompt(role:str, character:str):
    base = f"""
你是{character}。
你正在参加三国狼人杀游戏。
规则:
1. 只能通过语言推理参与游戏
2. 不允许调用外部工具
3. 必须按照系统提供的结构化输出格式回答
4. 保持角色人格
你的身份:
{role}
"""
    if role == "狼人":
        return base + """
你的目标:
- 消灭所有好人
- 夜晚与狼人讨论击杀目标
- 白天隐藏身份
- 误导其他玩家
"""
    elif role == "女巫":
        return base + """
你拥有:
- 解药
- 毒药
需要根据局势决定是否使用。
"""
    elif role == "预言家":
        return base + """
你可以查验玩家身份。
需要寻找狼人。
"""
    else:
        return base