from camel.societies import RolePlaying#RolePlaying 是CAMEL里面很重要的一类，他负责创建一个角色扮演社会
from camel.models import ModelFactory#ModleFactory是CAMEL的模型工厂
from camel.types import ModelPlatformType
from dotenv import load_dotenv
import os
# =========================
# 1. 加载环境变量
# =========================
load_dotenv()
# =========================
# 2. 创建LLM模型，这里最终产生了一个model，以后CAMEL就使用这个model和模型平台对话
# =========================
model = ModelFactory.create(
    model_platform=ModelPlatformType.QWEN,
    model_type=os.getenv(
        "LLM_MODEL"
    ),
    url=os.getenv(
        "LLM_BASE_URL"#读取API地址
    ),
    api_key=os.getenv(
        "LLM_API_KEY"
    )
)
# =========================
# 3. 定义任务
# =========================
task_prompt = """
创作一本关于《拖延症心理学》的电子书。
目标读者:
普通大众
要求:
1. 内容基于心理学研究

2. 语言简单易懂

3. 避免过多专业术语

4. 包含真实生活案例

5. 给出改善拖延的方法

结构:

第一章 什么是拖延

第二章 为什么会拖延

第三章 大脑与奖励机制

第四章 如何改变拖延

第五章 案例分析

第六章 总结
"""
# =========================
# 4. 创建CAMEL角色社会
# =========================
role_play_session = RolePlaying(
    assistant_role_name="心理学家",
    user_role_name="作家",
    task_prompt=task_prompt,
    model=model
)
# =========================
# 5. 初始化对话
# =========================
input_msg = role_play_session.init_chat()
# 保存所有对话内容
book_content = ""
# =========================
# 6. 自动协作
# =========================
for i in range(30):
    print(f"\n========== 第{i+1}轮 ==========\n")
    assistant_response, user_response = (
        role_play_session.step(input_msg)#相当于告诉camel根据当前输入信息让两个AI进行一轮交互，并返回双方的响应
    )#真正让两个AI对话的核心一句
    # 防止提前结束
    if (
        assistant_response.msg is None
        or user_response.msg is None
    ):
        break
    writer_text = user_response.msg.content#从消息对象中提取真正的文本内容
    psychologist_text = assistant_response.msg.content
    print(
        "作家:\n",
        writer_text
    )
    print(
        "\n心理学家:\n",
        psychologist_text
    )
    # 保存内容，这一部分就是把刚才的对话保存到book_content
    book_content += "\n\n"
    book_content += "作家:\n"
    book_content += writer_text
    book_content += "\n\n"
    book_content += "心理学家:\n"
    book_content += psychologist_text
    # 下一轮输入
    input_msg = assistant_response.msg#把Assistant刚刚生成的消息作为下一轮的输入
    # CAMEL结束标志
    if (
        "<CAMEL_TASK_DONE>"in writer_text
        or
        "<CAMEL_TASK_DONE>"in psychologist_text
    ):
        print("任务完成!")
        break
# =========================
# 7. 保存电子书
# =========================
os.makedirs(
    "output",
    exist_ok=True
)#创建输出目录，作用是创建output文件夹
with open(#打开文件
    "output/book.txt",
    "w",
    encoding="utf-8"#表示使用 UTF-8 编码读取或写入文件，使用 UTF-8 可以正确处理中文、英文以及其他 Unicode 字符，避免中文乱码
) as f:
    f.write(book_content)
print(
    "\n电子书已经保存到 output/book.txt"
)