# API-Agent

一、环境搭建（5分钟完成）
所需组件：
| 组件          | 版本       | 作用                     |
|---------------|------------|--------------------------|
| Python        | 3.10+      | 核心运行环境             |
| FastAPI       | 0.100.0+   | 测试引擎与报告服务       |
| SQLAlchemy    | 2.0.0+     | 测试结果持久化（SQLite） |
| OpenAI API    | gpt-4-turbo| 智能测试用例生成         |

二、操作步骤：
# 1. 创建虚拟环境
python -m venv test_agent && source test_agent/bin/activate

# 2. 安装依赖
pip install fastapi uvicorn sqlalchemy openai python-dotenv pytest

# 3. 初始化数据库（自动生成SQLite文件）
echo "SQLALCHEMY_DATABASE_URL = \"sqlite:///./test_results.db\"" > .env

三、操作流程
1.启动服务
uvicorn main:app --reload --port 8000

2.触发测试

curl -X POST "http://localhost:8000/test" \
-H "Content-Type: application/json" \
-d '{
  "api_spec": "POST /orders 创建订单。参数：amount>0, currency=USD/CNY。业务规则：若amount>1000需风控审核",
  "target_url": "https://api.yourdomain.com/orders"
}'

3.查看报告
浏览器访问 http://localhost:8000/docs → 点击/test → 查看实时报告
数据库结果：sqlite3 test_results.db "SELECT * FROM results;"

4.技术架构说明

+-------------------+      +-------------------+      +-------------------+
| 用户输入（API规范）| ----> | 智能测试生成器 | ----> | 测试执行引擎 | ----> | 报告服务与数据库 |
+-------------------+      +-------------------+      +-------------------+
                     |      | (LLM驱动)         |      | (动态请求+智能断言)|
                     |      | test_generator.py |      | test_engine.py     |
                     |      +-------------------+      +-------------------+
                                             |                               |
                                             |                               |
                                             v                               v
                                  +-------------------+           +-------------------+
                                  | 测试结果持久化 |           | 实时报告界面 (FastAPI) |
                                  | (SQLite)       |           +-------------------+
                                  +-------------------+
