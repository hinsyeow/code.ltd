"""
code.ltd 工作流调度引擎 (完整版)
参考: Google / Amazon / Meta / Netflix / Stripe 最佳实践
"""

from typing import Optional, Any
from pydantic import BaseModel

from code_ltd.agents.product.manager import ProductManager
from code_ltd.agents.requirements.analyzer import RequirementsAnalyzer
from code_ltd.agents.design_review.reviewer import DesignReviewer
from code_ltd.agents.codegen.generator import CodeGenerator
from code_ltd.agents.code_review.reviewer import CodeReviewer
from code_ltd.agents.security.auditor import SecurityAuditor
from code_ltd.agents.testing.runner import TestRunner
from code_ltd.agents.deployment.deployer import Deployer
from code_ltd.agents.monitoring.monitor import Monitoring


class PipelineResult(BaseModel):
    """完整流水线执行结果"""
    success: bool
    phase: str                          # 在哪个阶段完成/阻塞
    pr_doc: Optional[Any] = None        # Phase 0: 产品定义
    requirements_doc: Optional[str] = None  # Phase 1: 需求文档
    design_doc: Optional[Any] = None    # Phase 2: 设计评审
    generated_code: Optional[dict] = None  # Phase 3: 生成代码
    code_review: Optional[dict] = None  # Phase 4: 代码审查
    security_audit: Optional[dict] = None  # Phase 5: 安全审计
    test_results: Optional[dict] = None    # Phase 6: 测试结果
    deployment: Optional[dict] = None   # Phase 7: 部署配置
    monitoring: Optional[Any] = None    # Phase 8: 监控配置
    blocked_reason: Optional[str] = None


class CodeLtdEngine:
    """
    code.ltd 工作流引擎
    
    完整 8 阶段研发流水线：
    0. 产品定义 (Amazon Working Backwards)
    1. 需求分析
    2. 技术设计评审 (Google Design Doc)
    3. 代码生成 (AI Coding)
    4. 代码审查 (Google CR 规范)
    5. 安全审计 (Amazon SDL + OWASP)
    6. 测试验证
    7. 部署上线 (Netflix 灰度发布)
    8. 上线监控 (Google SRE 黄金信号)
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        
        self.product_manager = ProductManager(config)
        self.requirements_analyzer = RequirementsAnalyzer(config)
        self.design_reviewer = DesignReviewer(config)
        self.code_generator = CodeGenerator(config)
        self.code_reviewer = CodeReviewer(config)
        self.security_auditor = SecurityAuditor(config)
        self.test_runner = TestRunner(config)
        self.deployer = Deployer(config)
        self.monitoring = Monitoring(config)
    
    def run(self, requirement: str, skip_phases: list = None) -> PipelineResult:
        """
        运行完整研发流水线
        
        Args:
            requirement: 自然语言需求描述
            skip_phases: 跳过的阶段列表 (用于调试)
        Returns:
            PipelineResult: 各阶段完整结果
        """
        skip = skip_phases or []
        result = PipelineResult(success=False, phase="starting")
        
        try:
            # ===== Phase 0: 产品定义 (Amazon Working Backwards) =====
            if "product" not in skip:
                result.phase = "product"
                result.pr_doc = self.product_manager.write_pr_faq(requirement)
                prd = self.product_manager.write_prd(result.pr_doc)
            
            # ===== Phase 1: 需求分析 =====
            if "requirements" not in skip:
                result.phase = "requirements"
                result.requirements_doc = self.requirements_analyzer.analyze(requirement)
            
            # ===== Phase 2: 技术设计评审 (Google Design Doc) =====
            if "design" not in skip:
                result.phase = "design"
                result.design_doc = self.design_reviewer.generate_design_doc(
                    result.requirements_doc or requirement
                )
                review = self.design_reviewer.review(result.design_doc)
                
                # 质量门禁: 设计评审不通过则阻塞
                if review["status"] == "rejected":
                    result.blocked_reason = f"设计评审未通过: {review['recommendation']}"
                    return result
            
            # ===== Phase 3: 代码生成 =====
            if "codegen" not in skip:
                result.phase = "codegen"
                result.generated_code = self.code_generator.generate(
                    result.requirements_doc or requirement
                )
            
            # ===== Phase 4: 代码审查 (Google CR 规范) =====
            if "code_review" not in skip and result.generated_code:
                result.phase = "code_review"
                result.code_review = self.code_reviewer.review(
                    result.generated_code.get("files", {})
                ).model_dump()
                
                # 质量门禁: 有 BLOCKER 则阻塞
                if not result.code_review["approved"]:
                    blockers = [c for c in result.code_review["comments"]
                               if c["severity"] == "blocker"]
                    if blockers:
                        result.blocked_reason = f"代码审查发现 {len(blockers)} 个阻塞问题"
                        return result
            
            # ===== Phase 5: 安全审计 (Amazon SDL) =====
            if "security" not in skip and result.generated_code:
                result.phase = "security"
                audit = self.security_auditor.audit(
                    result.generated_code.get("files", {}),
                    result.generated_code.get("dependencies", [])
                )
                result.security_audit = audit.model_dump()
                
                # 质量门禁: CRITICAL 安全问题强制阻塞
                if not audit.passed:
                    result.blocked_reason = f"安全审计不通过 (风险等级: {audit.risk_level})"
                    return result
            
            # ===== Phase 6: 测试验证 =====
            if "testing" not in skip and result.generated_code:
                result.phase = "testing"
                result.test_results = self.test_runner.run(result.generated_code)
            
            # ===== Phase 7: 部署上线 (Netflix 灰度发布) =====
            if "deployment" not in skip and result.generated_code:
                result.phase = "deployment"
                result.deployment = self.deployer.deploy(result.generated_code)
            
            # ===== Phase 8: 上线监控 (Google SRE) =====
            if "monitoring" not in skip:
                result.phase = "monitoring"
                project_type = (result.generated_code or {}).get("project_type", "web-api")
                result.monitoring = self.monitoring.generate_monitoring_config(project_type)
            
            result.success = True
            result.phase = "completed"
            return result
            
        except Exception as e:
            result.blocked_reason = f"Phase [{result.phase}] 异常: {str(e)}"
            return result
    
    def run_step(self, step: str, input_data: Any) -> Any:
        """
        运行单个步骤
        
        Args:
            step: 步骤名称
            input_data: 输入数据
        """
        steps = {
            "product": self.product_manager.write_pr_faq,
            "requirements": self.requirements_analyzer.analyze,
            "design": self.design_reviewer.generate_design_doc,
            "codegen": self.code_generator.generate,
            "code_review": lambda x: self.code_reviewer.review(x.get("files", {})),
            "security": lambda x: self.security_auditor.audit(x.get("files", {})),
            "testing": self.test_runner.run,
            "deployment": self.deployer.deploy,
            "monitoring": self.monitoring.generate_monitoring_config,
        }
        
        if step not in steps:
            raise ValueError(f"未知步骤: {step}. 可用步骤: {list(steps.keys())}")
        
        return steps[step](input_data)
