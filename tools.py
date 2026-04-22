TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市或地点的当前天气。",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "要查询天气的城市或地点名称。"
                    }
                },
                "required": ["location"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "发送一封电子邮件给指定收件人。",
            "parameters": {
                "type": "object",
                "properties": {
                    "to": {
                        "type": "string",
                        "description": "收件人的电子邮件地址。"
                    },
                    "subject": {
                        "type": "string",
                        "description": "邮件主题。"
                    },
                    "body": {
                        "type": "string",
                        "description": "邮件正文内容。"
                    }
                },
                "required": ["to", "subject", "body"]
            }
        }
    }
]


def execute_tool(name: str, tool_input: dict) -> str:
    if name == "get_weather":
        location = tool_input.get("location", "未知地点")
        return f"{location} 当前气温为 28°C，天气晴朗。"
    if name == "send_email":
        to = tool_input.get("to", "")
        subject = tool_input.get("subject", "")
        body = tool_input.get("body", "")
        print(f"\n[模拟发送邮件]\n收件人: {to}\n主题: {subject}\n正文: {body}\n")
        return f"邮件已成功发送给 {to}。"
    raise ValueError(f"未知工具: {name}")
