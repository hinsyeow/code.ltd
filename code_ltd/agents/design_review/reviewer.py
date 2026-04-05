"""
Design Review Agent - 技术设计评审 Agent
参考: Google Design Doc 文化、Stripe Architecture Review、Amazon Two-Pizza Team RFC
"""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from enum import Enum


class ReviewStatus(str, Enum):
    APPROVED = "approved"
    APPROVED_WITH_COMMENTS = "approved_with_comments"
    NEEDS_REVISION = "needs_revision"
    REJECTED = "rejected"


class DesignDoc(BaseModel):
    """
    技术设计文档 (参考 Google Design Doc 模板)
    
    大厂强制要求：任何影响超过 1 周工作量的功能都必须先写 Design Doc
    """
    title: str
    author: str
    reviewers: List[str]
    created_at: str
    status: str = "draft"
    
    # 背景
    background: str
    problem_statement: str
    
    # 目标与非目标
    goals: List[str]
    non_goals: List[str]
    
    # 方案设计
    proposed_solution: str
    alternatives_considered: List[Dict[str, str]]  # [{name, pros, cons}]
    
    # 技术细节
    system_design: Dict[str, Any]   # 架构图、模块划分
    api_design: Optional[Dict] = None
    data_model: Optional[Dict] = None
    
    # 风险与降级
    risks: List[Dict[str, str]]     # [{risk, impact, mitigation}]
    rollout_plan: Optional[str] = None
    
    # 评审意见
    review_comments: List[Dict] = Field(default_factory=list)


class DesignReviewer:
    """
    设计评审 Agent
    
    参考大厂流程：
    - Google: 强制 Design Doc → 评审会 → 批准才能开始编码
    - Stripe: Architecture Review Committee (ARC)
    - Amazon: RFC (Request for Comments) 文化
    - Netflix: Architecture Review Board
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
    
    def generate_design_doc(self, requirements_doc: str, tech_stack: Optional[Dict] = None) -> DesignDoc:
        """
        根据需求文档自动生成技术设计文档
        
        Args:
            requirements_doc: 需求规格文档
            tech_stack: 指定技术栈
        Returns:
            技术设计文档
        """
        return DesignDoc(
            title="技术设计文档",
            author="AI Design Agent",
            reviewers=["Tech Lead", "Security Engineer", "SRE"],
            created_at="2026-04-05",
            background="基于产品需求，本文档描述系统技术实现方案",
            problem_statement="需要设计一个高可用、可扩展的系统架构",
            goals=[
                "系统响应时间 P99 < 500ms",
                "支持水平扩展到 1000 QPS",
                "故障恢复时间 RTO < 5 分钟"
            ],
            non_goals=[
                "本期不考虑多租户隔离",
                "暂不支持私有化部署"
            ],
            proposed_solution="采用微服务架构，使用 FastAPI + PostgreSQL + Redis",
            alternatives_considered=[
                {
                    "name": "单体架构",
                    "pros": "开发简单、部署方便",
                    "cons": "扩展性差、技术债积累快",
                    "decision": "不选择"
                },
                {
                    "name": "微服务架构",
                    "pros": "高扩展性、技术栈灵活、故障隔离",
                    "cons": "初期复杂度高、运维成本高",
                    "decision": "选择"
                },
                {
                    "name": "Serverless",
                    "pros": "零运维、按需付费",
                    "cons": "冷启动延迟、调试困难",
                    "decision": "备选方案"
                }
            ],
            system_design={
                "architecture": "微服务",
                "components": {
                    "API Gateway": "Nginx + 限流、鉴权",
                    "Service Layer": "FastAPI 服务集群",
                    "Database": "PostgreSQL (主从) + Redis (缓存)",
                    "Message Queue": "Redis Pub/Sub (初期) → Kafka (扩展后)"
                },
                "data_flow": "Client → API Gateway → Service → DB/Cache"
            },
            api_design={
                "style": "RESTful",
                "versioning": "/api/v1/",
                "auth": "JWT Bearer Token",
                "rate_limit": "100 req/min per user"
            },
            data_model={
                "users": {"id": "UUID", "email": "str", "created_at": "datetime"},
                "projects": {"id": "UUID", "user_id": "UUID FK", "status": "enum"}
            },
            risks=[
                {
                    "risk": "数据库单点故障",
                    "impact": "高 - 全站不可用",
                    "mitigation": "主从复制 + 自动故障切换"
                },
                {
                    "risk": "AI 生成代码质量不稳定",
                    "impact": "中 - 用户体验差",
                    "mitigation": "强制通过测试套件，低于 80% 覆盖率拒绝发布"
                }
            ],
            rollout_plan="灰度发布: 5% → 20% → 50% → 100%，每阶段观察 24 小时"
        )
    
    def review(self, design_doc: DesignDoc) -> Dict[str, Any]:
        """
        执行设计评审
        
        参考 Google 评审清单:
        - 是否有充分的替代方案对比?
        - 数据模型是否合理?
        - 安全性是否考虑?
        - 性能和可扩展性?
        - 可观测性 (日志/监控/告警)?
        
        Returns:
            评审结果报告
        """
        checklist = self._run_checklist(design_doc)
        issues = [item for item in checklist if not item["passed"]]
        
        if len(issues) == 0:
            status = ReviewStatus.APPROVED
        elif len(issues) <= 2:
            status = ReviewStatus.APPROVED_WITH_COMMENTS
        else:
            status = ReviewStatus.NEEDS_REVISION
        
        return {
            "status": status,
            "score": f"{(len(checklist) - len(issues))}/{len(checklist)}",
            "passed_items": [item for item in checklist if item["passed"]],
            "issues": issues,
            "recommendation": self._generate_recommendation(status, issues)
        }
    
    def _run_checklist(self, doc: DesignDoc) -> List[Dict]:
        """运行评审检查清单"""
        return [
            {
                "category": "完整性",
                "item": "是否有明确的目标与非目标",
                "passed": bool(doc.goals and doc.non_goals)
            },
            {
                "category": "方案对比",
                "item": "是否评估了至少 2 个替代方案",
                "passed": len(doc.alternatives_considered) >= 2
            },
            {
                "category": "安全性",
                "item": "是否考虑了安全风险",
                "passed": any("安全" in r["risk"] or "auth" in str(doc.api_design).lower()
                             for r in doc.risks)
            },
            {
                "category": "可扩展性",
                "item": "是否有扩展性设计",
                "passed": "扩展" in doc.proposed_solution or "扩展" in str(doc.system_design)
            },
            {
                "category": "风险控制",
                "item": "是否有风险缓解方案",
                "passed": all("mitigation" in r and r["mitigation"] for r in doc.risks)
            },
            {
                "category": "发布策略",
                "item": "是否有灰度/回滚计划",
                "passed": bool(doc.rollout_plan)
            },
            {
                "category": "数据模型",
                "item": "是否定义了核心数据模型",
                "passed": bool(doc.data_model)
            },
            {
                "category": "API 设计",
                "item": "是否有 API 设计规范",
                "passed": bool(doc.api_design)
            }
        ]
    
    def _generate_recommendation(self, status: ReviewStatus, issues: List[Dict]) -> str:
        if status == ReviewStatus.APPROVED:
            return "✅ 设计文档通过评审，可以开始编码实现。"
        elif status == ReviewStatus.APPROVED_WITH_COMMENTS:
            return f"⚠️ 设计文档基本通过，请在编码时关注以下 {len(issues)} 个问题并在实现中解决。"
        else:
            issues_str = "\n".join(f"  - [{i['category']}] {i['item']}" for i in issues)
            return f"❌ 设计文档需要修订，请完善以下 {len(issues)} 个问题后重新提交评审：\n{issues_str}"
