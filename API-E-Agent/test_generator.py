import openai
from dotenv import load_dotenv

load_dotenv()

def generate_test_cases(api_spec: str) -> list:
    """基于OpenAPI规范自动生成测试用例（含业务逻辑断言）"""
    response = openai.ChatCompletion.create(
        model="gpt-4-turbo",
        messages=[
            {"role": "system", "content": "你是一名资深API测试工程师，请生成覆盖边界值、异常流、业务逻辑的测试用例。要求：1. 包含正向/负向用例 2. 断言需验证业务规则（如'订单金额>0'）"},
            {"role": "user", "content": f"API规范：{api_spec}"}
        ]
    )
    return eval(response.choices[0].message.content)  # LLM输出为Python列表