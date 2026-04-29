import requests
from sqlalchemy import create_engine, Column, Integer, String
from fastapi import FastAPI

# 数据库模型
class TestResult(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True)
    api_endpoint = Column(String)
    status = Column(String)  # PASS/FAIL
    error_detail = Column(String, nullable=True)

# 执行测试
def run_test(endpoint: str, test_case: dict):
    try:
        resp = requests.request(
            method=test_case["method"],
            url=endpoint,
            json=test_case["payload"]
        )
        # 智能断言：解析LLM生成的业务规则
        assert eval(test_case["assertion"], {}, {"response": resp.json()})
        return TestResult(status="PASS")
    except Exception as e:
        return TestResult(status="FAIL", error_detail=str(e))