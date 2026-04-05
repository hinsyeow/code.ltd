"""
Code Review Agent - 代码审查 Agent
参考: Google Code Review Guidelines、Meta Phabricator 流程、Stripe 代码质量标准
"""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel
from enum import Enum


class ReviewSeverity(str, Enum):
    BLOCKER = "blocker"       # 阻塞发布，必须修复
    MAJOR = "major"           # 重要问题，强烈建议修复
    MINOR = "minor"           # 小问题，建议修复
    NIT = "nit"               # 代码风格，可选修复
    PRAISE = "praise"         # 好的代码，表扬


class ReviewComment(BaseModel):
    file: str
    line: Optional[int] = None
    severity: ReviewSeverity
    category: str             # bug / security / performance / style / readability
    message: str
    suggestion: Optional[str] = None


class CodeReviewResult(BaseModel):
    approved: bool
    score: int               # 0-100
    summary: str
    comments: List[ReviewComment]
    metrics: Dict[str, Any]  # 代码质量指标


class CodeReviewer:
    """
    代码审查 Agent
    
    参考大厂流程：
    - Google: 明确的 Code Review 文化与规范 (google.github.io/eng-practices)
      * 每个 CL (Change List) 必须经过至少 1 名评审者批准
      * 评审者关注: 设计、功能、复杂度、测试、命名、注释、风格
    - Meta: Phabricator 差异化评审，强调"Ship It" vs "Needs Revision"
    - Stripe: 关注安全性、幂等性、错误处理、可观测性
    - Airbnb: JavaScript/Python 风格指南强制检查
    """
    
    # Google 代码评审核心原则
    REVIEW_PRINCIPLES = [
        "代码是否做了它应该做的事?",
        "代码是否有充分的测试?",
        "代码是否过于复杂? (过早优化? 过度抽象?)",
        "命名是否清晰表达意图?",
        "注释是否解释了'为什么'而非'是什么'?",
        "是否有安全隐患?",
        "是否有性能问题?"
    ]
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.standards = config.get("standards", "google")  # google / airbnb / pep8
    
    def review(self, code_files: Dict[str, str]) -> CodeReviewResult:
        """
        执行代码审查
        
        参考 Google CR 流程：
        1. 先看整体设计
        2. 然后看关键文件
        3. 最后看细节
        
        Args:
            code_files: {filename: code_content}
        Returns:
            代码审查结果
        """
        all_comments = []
        metrics = {}
        
        for filename, content in code_files.items():
            file_comments = self._review_file(filename, content)
            all_comments.extend(file_comments)
            metrics[filename] = self._calculate_metrics(content)
        
        blockers = [c for c in all_comments if c.severity == ReviewSeverity.BLOCKER]
        majors = [c for c in all_comments if c.severity == ReviewSeverity.MAJOR]
        
        approved = len(blockers) == 0 and len(majors) <= 2
        score = max(0, 100 - len(blockers) * 20 - len(majors) * 10 - 
                   len([c for c in all_comments if c.severity == ReviewSeverity.MINOR]) * 3)
        
        return CodeReviewResult(
            approved=approved,
            score=score,
            summary=self._generate_summary(approved, blockers, majors, all_comments),
            comments=all_comments,
            metrics=metrics
        )
    
    def _review_file(self, filename: str, content: str) -> List[ReviewComment]:
        """审查单个文件"""
        comments = []
        lines = content.split('\n')
        
        for i, line in enumerate(lines, 1):
            # 检查潜在问题
            checks = self._run_checks(filename, line, i, content)
            comments.extend(checks)
        
        return comments
    
    def _run_checks(self, filename: str, line: str, lineno: int, full_content: str) -> List[ReviewComment]:
        """运行代码检查规则"""
        comments = []
        
        # 安全检查
        if any(danger in line for danger in ['eval(', 'exec(', 'shell=True', 'os.system(']):
            comments.append(ReviewComment(
                file=filename, line=lineno,
                severity=ReviewSeverity.BLOCKER,
                category="security",
                message="⛔ 危险函数调用，存在代码注入风险",
                suggestion="使用安全的替代方案，如 subprocess.run(args, shell=False)"
            ))
        
        # 硬编码密钥检查 (参考 Stripe 的安全实践)
        if any(kw in line.lower() for kw in ['password =', 'secret =', 'api_key =', 'token =']):
            if '""' not in line and "''" not in line and 'env' not in line.lower():
                comments.append(ReviewComment(
                    file=filename, line=lineno,
                    severity=ReviewSeverity.BLOCKER,
                    category="security",
                    message="⛔ 疑似硬编码敏感信息",
                    suggestion="使用环境变量: os.environ.get('SECRET_KEY')"
                ))
        
        # 过长函数检查 (Google 风格: 函数应 < 40 行)
        # 空异常处理检查 (Meta 风格: 不允许 bare except)
        if line.strip() == 'except:' or line.strip() == 'except Exception:':
            comments.append(ReviewComment(
                file=filename, line=lineno,
                severity=ReviewSeverity.MAJOR,
                category="bug",
                message="⚠️ 过于宽泛的异常捕获会隐藏真实错误",
                suggestion="捕获具体的异常类型: except ValueError as e:"
            ))
        
        # TODO 注释检查
        if 'TODO' in line or 'FIXME' in line or 'HACK' in line:
            comments.append(ReviewComment(
                file=filename, line=lineno,
                severity=ReviewSeverity.MINOR,
                category="readability",
                message=f"📝 发现未完成的 {line.strip().split()[0]}",
                suggestion="关联到 Issue Tracker，避免技术债积累"
            ))
        
        # 行长度检查 (PEP8: 79, Google: 80, Airbnb: 100)
        max_line = self.config.get("max_line_length", 120)
        if len(line) > max_line:
            comments.append(ReviewComment(
                file=filename, line=lineno,
                severity=ReviewSeverity.NIT,
                category="style",
                message=f"行长度 {len(line)} 超过 {max_line} 字符",
                suggestion="拆分长行以提高可读性"
            ))
        
        return comments
    
    def _calculate_metrics(self, content: str) -> Dict[str, Any]:
        """计算代码质量指标"""
        lines = content.split('\n')
        code_lines = [l for l in lines if l.strip() and not l.strip().startswith('#')]
        comment_lines = [l for l in lines if l.strip().startswith('#')]
        
        return {
            "total_lines": len(lines),
            "code_lines": len(code_lines),
            "comment_lines": len(comment_lines),
            "comment_ratio": f"{len(comment_lines)/max(len(code_lines), 1)*100:.1f}%",
            "has_docstrings": '"""' in content or "'''" in content
        }
    
    def _generate_summary(self, approved: bool, blockers: list, majors: list, all_comments: list) -> str:
        status = "✅ LGTM (Looks Good To Me)" if approved else "❌ Needs Revision"
        return (
            f"{status}\n"
            f"阻塞问题: {len(blockers)} | 重要问题: {len(majors)} | "
            f"总评论: {len(all_comments)}"
        )
    
    def generate_review_checklist(self) -> List[str]:
        """
        生成代码评审检查清单 (参考 Google Engineering Practices)
        """
        return [
            "[ ] 代码实现了 CL 描述中的功能",
            "[ ] 测试覆盖关键路径和边界情况",
            "[ ] 没有过于复杂的设计 (YAGNI 原则)",
            "[ ] 命名清晰，见名知义",
            "[ ] 注释解释了'为什么'，而不只是'是什么'",
            "[ ] 没有硬编码的配置和密钥",
            "[ ] 错误处理完整，不吞异常",
            "[ ] 没有 N+1 查询等性能问题",
            "[ ] 日志记录了足够的调试信息",
            "[ ] 向后兼容性 (如有 API 变更)"
        ]
