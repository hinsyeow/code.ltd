"""
Product Manager Agent - 产品经理 Agent
参考: Amazon "Working Backwards" PR/FAQ 机制、Google PRD 流程
"""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel


class PRDoc(BaseModel):
    """Press Release / FAQ 文档（Amazon 式产品立项）"""
    title: str
    headline: str           # 一句话说明产品价值
    problem: str            # 解决什么问题
    solution: str           # 我们的方案
    target_users: List[str] # 目标用户
    key_metrics: List[str]  # 北极星指标
    faq: Dict[str, str]     # 常见问题与解答
    out_of_scope: List[str] # 明确不做什么（防止 scope creep）


class ProductRequirementsDoc(BaseModel):
    """PRD - 产品需求文档（参考 Google/Meta 模版）"""
    background: str           # 背景与动机
    objectives: List[str]     # OKR / 目标
    user_stories: List[str]   # 用户故事 (As a... I want... So that...)
    acceptance_criteria: List[str]  # 验收标准
    non_goals: List[str]      # 明确不做事项
    milestones: List[Dict]    # 里程碑时间表
    success_metrics: List[str]  # 成功度量指标


class ProductManager:
    """
    产品经理 Agent
    
    参考大厂流程：
    - Amazon: Working Backwards (PR/FAQ first)
    - Google: OKR + PRD + 设计评审
    - Meta: 用户故事 + 数据驱动决策
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
    
    def write_pr_faq(self, raw_idea: str) -> PRDoc:
        """
        Amazon 式 Working Backwards: 先写新闻稿，再做产品
        
        Args:
            raw_idea: 原始想法描述
        Returns:
            PR/FAQ 文档
        """
        return PRDoc(
            title="产品立项文档",
            headline=f"用 AI 自动完成: {raw_idea}",
            problem="传统软件开发耗时耗力，需要多个角色协作",
            solution="单一 AI Agent 流水线，端到端完成需求→交付",
            target_users=["独立开发者", "小型创业团队", "企业内部工具团队"],
            key_metrics=[
                "从需求到可运行代码的时间 < 10 分钟",
                "代码测试通过率 > 90%",
                "用户满意度 NPS > 50"
            ],
            faq={
                "生成的代码质量如何?": "通过自动化测试和代码审查确保质量",
                "支持哪些编程语言?": "Python, TypeScript, Go (逐步扩展)",
                "如何处理复杂需求?": "拆分为多个子任务，分步执行"
            },
            out_of_scope=[
                "不替代人工的创意设计工作",
                "不处理高度定制化的遗留系统迁移",
                "v1.0 不支持多人协作"
            ]
        )
    
    def write_prd(self, pr_doc: PRDoc) -> ProductRequirementsDoc:
        """
        基于 PR/FAQ 生成完整 PRD
        
        Args:
            pr_doc: PR/FAQ 文档
        Returns:
            PRD 文档
        """
        return ProductRequirementsDoc(
            background=f"背景: {pr_doc.problem}。我们的定位: {pr_doc.solution}",
            objectives=[
                "O1: 将软件开发效率提升 10x",
                "KR1: 90% 的需求在 10 分钟内生成可运行代码",
                "KR2: 代码缺陷率低于人工编写的 50%"
            ],
            user_stories=[
                "作为独立开发者，我希望输入一段需求描述就能得到完整项目代码，这样我可以快速验证想法",
                "作为项目经理，我希望看到完整的需求分析报告，这样我可以确认 AI 正确理解了需求",
                "作为 CTO，我希望所有生成的代码都经过安全审计，这样我可以放心上线"
            ],
            acceptance_criteria=[
                "给定自然语言需求，5 分钟内返回完整代码",
                "生成代码必须通过所有自动化测试",
                "必须包含部署配置文件",
                "必须提供中文需求分析报告"
            ],
            non_goals=[
                "不提供 UI/UX 设计服务",
                "不负责运维监控告警",
                "v1.0 不支持微服务架构"
            ],
            milestones=[
                {"phase": "M1", "goal": "核心流水线可用", "deadline": "2026-Q2"},
                {"phase": "M2", "goal": "安全审计集成", "deadline": "2026-Q3"},
                {"phase": "M3", "goal": "多语言支持", "deadline": "2026-Q4"}
            ],
            success_metrics=[
                "DAU (日活) 增长率 > 20% MoM",
                "平均代码生成时间 < 8 分钟",
                "用户留存率 (30日) > 40%"
            ]
        )
    
    def prioritize_features(self, features: List[str]) -> List[Dict]:
        """
        使用 RICE 框架 (Intercom) 或 MoSCoW 方法进行需求优先级排序
        
        Args:
            features: 功能列表
        Returns:
            排序后的功能列表，含优先级评分
        """
        # RICE: Reach × Impact × Confidence / Effort
        prioritized = []
        for i, feature in enumerate(features):
            prioritized.append({
                "feature": feature,
                "priority": "Must Have" if i < 2 else "Should Have" if i < 4 else "Could Have",
                "rice_score": max(100 - i * 15, 10)
            })
        return sorted(prioritized, key=lambda x: x["rice_score"], reverse=True)
