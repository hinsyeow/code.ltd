"""
Code Generator Agent - 代码生成 Agent
"""

from typing import Optional, Dict, Any
from pydantic import BaseModel


class GeneratedCode(BaseModel):
    """生成的代码结构"""
    files: Dict[str, str]  # filename -> content
    project_type: str
    dependencies: list[str]


class CodeGenerator:
    """
    代码生成 Agent
    
    根据需求规格文档自动生成完整项目代码
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.model = self.config.get("model", "gpt-4")
    
    def generate(self, requirements_doc: str) -> Dict[str, Any]:
        """
        根据需求文档生成代码
        
        Args:
            requirements_doc: 需求规格文档
            
        Returns:
            生成的代码结构
        """
        # 解析需求文档，确定项目类型
        project_type = self._detect_project_type(requirements_doc)
        
        # 生成项目结构
        if project_type == "web-api":
            return self._generate_web_api(requirements_doc)
        elif project_type == "web-app":
            return self._generate_web_app(requirements_doc)
        elif project_type == "cli-tool":
            return self._generate_cli_tool(requirements_doc)
        else:
            return self._generate_generic(requirements_doc)
    
    def _detect_project_type(self, doc: str) -> str:
        """检测项目类型"""
        doc_lower = doc.lower()
        if "api" in doc_lower or "接口" in doc:
            return "web-api"
        elif "前端" in doc or "web" in doc_lower:
            return "web-app"
        elif "命令行" in doc or "cli" in doc_lower:
            return "cli-tool"
        return "generic"
    
    def _generate_web_api(self, doc: str) -> Dict[str, Any]:
        """生成 Web API 项目"""
        return {
            "files": {
                "main.py": '''"""FastAPI 主入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "API Service"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
''',
                "requirements.txt": "fastapi>=0.100.0\nuvicorn>=0.23.0\npydantic>=2.0.0",
                "config.py": '''"""配置管理"""
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "API Service"
    debug: bool = False
    database_url: str = "sqlite:///./data.db"

settings = Settings()
''',
                "README.md": "# API Service\n\n## 运行\n\n```bash\npip install -r requirements.txt\nuvicorn main:app --reload\n```"
            },
            "project_type": "web-api",
            "dependencies": ["fastapi", "uvicorn", "pydantic"]
        }
    
    def _generate_web_app(self, doc: str) -> Dict[str, Any]:
        """生成 Web 应用"""
        return {
            "files": {
                "index.html": "<!DOCTYPE html>\n<html>\n<head>\n  <title>Web App</title>\n</head>\n<body>\n  <h1>Hello World</h1>\n</body>\n</html>",
                "styles.css": "body { font-family: sans-serif; }",
                "app.js": "console.log('App initialized');"
            },
            "project_type": "web-app",
            "dependencies": []
        }
    
    def _generate_cli_tool(self, doc: str) -> Dict[str, Any]:
        """生成 CLI 工具"""
        return {
            "files": {
                "main.py": "#!/usr/bin/env python3\nimport sys\n\ndef main():\n    print('CLI Tool')\n\nif __name__ == '__main__':\n    main()"
            },
            "project_type": "cli-tool",
            "dependencies": []
        }
    
    def _generate_generic(self, doc: str) -> Dict[str, Any]:
        """生成通用项目"""
        return {
            "files": {},
            "project_type": "generic",
            "dependencies": []
        }