# IntentHub Service

IntentHub 是一个基于 FastAPI 的意图识别服务，提供 RESTful API 接口，支持模型热更新、参数校验和统一的日志记录。

## 功能特性

*   **FastAPI 接口**：提供标准 RESTful API，包含 Swagger UI 文档。
*   **模型热更新**：支持在不重启服务的情况下动态更新模型 ID。
*   **配置管理**：基于 Pydantic 的配置管理，支持环境变量和 `.env` 文件。
*   **日志记录**：集成了 Loguru，支持控制台彩色输出和文件日志（按天/大小分割）。
*   **异常处理**：全局异常捕获，返回统一的 JSON 错误响应。

## 安装说明

1.  **克隆代码库**

    ```bash
    git clone https://github.com/Qian-456/IntentHub.git
    cd IntentHub
    ```

2.  **创建虚拟环境 (可选但推荐)**

    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/MacOS
    source venv/bin/activate
    ```

3.  **安装依赖**

    ```bash
    pip install -r requirements.txt
    ```

## 配置说明

在项目根目录下创建 `.env` 文件，或者直接设置环境变量。

示例 `.env` 文件：

```ini
# 项目配置
PROJECT_NAME="IntentHub Service"
DEBUG=False

# 日志配置
LOG_LEVEL=INFO
LOG_DIR=logs
LOG_RETENTION="30 days"
LOG_ROTATION="10 MB"

# 模型配置
DASHSCOPE_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
MODEL_ID=your_own_model_id
```

| 变量名 | 必填 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- |
| `DASHSCOPE_API_KEY` | 是 | 无 | Dashscope API Key |
| `MODEL_ID` | 是 | `qwen3-8b-ft-202601281959-5f81-intent` | 初始模型 ID |
| `LOG_LEVEL` | 否 | `INFO` | 日志级别 (DEBUG, INFO, WARNING, ERROR) |

## 运行服务

使用 `uvicorn` 启动服务：

```bash
# 开发模式 (支持代码热重载)
uvicorn service.api.main:app --reload

# 生产模式
uvicorn service.api.main:app --host 0.0.0.0 --port 8000
```

服务启动后，可以访问：
*   **Swagger UI 文档**: [http://localhost:8000/docs](http://localhost:8000/docs)
*   **ReDoc 文档**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## 接口使用说明

### 1. 意图识别 (Predict)

*   **Endpoint**: `POST /api/v1/predict`
*   **Request Body**:
    ```json
    {
      "text": "紧急"
    }
    ```
*   **Response**:
    ```json
    {
      "intent": "紧急"
    }
    ```

### 2. 模型热更新 (Hot Reload)

在不中断服务的情况下更新模型 ID。

*   **Endpoint**: `POST /api/v1/model/reload`
*   **Request Body**:
    ```json
    {
      "model_id": "new-model-id-v2"
    }
    ```
*   **Response**:
    ```json
    {
      "message": "Model updated successfully.",
      "old_model_id": "old-model-id-v1",
      "new_model_id": "new-model-id-v2"
    }
    ```

## 开发与测试

运行所有测试用例：

```bash
python -m pytest tests/
```

## 目录结构

```
IntentHub/
├── service/
│   ├── api/            # API 路由、Schema、异常处理
│   ├── core/           # 核心逻辑 (Config, Logger, Model)
│   └── utils/          # 工具函数
├── tests/              # 测试用例
├── logs/               # 日志文件 (自动生成)
├── .env                # 配置文件 (需手动创建)
├── requirements.txt    # 原始依赖
├── service_requirements.txt # 服务依赖
└── README.md           # 说明文档
```
