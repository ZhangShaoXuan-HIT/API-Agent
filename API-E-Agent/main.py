from fastapi import FastAPI
from test_engine import run_test

app = FastAPI()

@app.post("/test")
def trigger_test(api_spec: str, target_url: str):
    test_cases = generate_test_cases(api_spec)
    results = [run_test(target_url, case) for case in test_cases]
    # 自动保存至SQLite数据库
    save_to_db(results)  
    return {"total": len(results), "passed": sum(1 for r in results if r.status=="PASS")}