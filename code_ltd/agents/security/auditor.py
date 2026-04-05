"""
Security Audit Agent - 安全审计 Agent
参考: Amazon SDL (Security Development Lifecycle)、Google SLSA 框架、OWASP Top 10
"""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel
from enum import Enum


class SecuritySeverity(str, Enum):
    CRITICAL = "critical"   # 必须立即修复，阻塞发布
    HIGH = "high"           # 24小时内修复
    MEDIUM = "medium"       # 下个迭代修复
    LOW = "low"             # 可以计划修复
    INFO = "info"           # 建议改进


class SecurityIssue(BaseModel):
    id: str                          # CVE ID 或自定义 ID
    title: str
    severity: SecuritySeverity
    category: str                    # OWASP 类别
    description: str
    affected_file: Optional[str] = None
    affected_line: Optional[int] = None
    remediation: str                 # 修复建议
    references: List[str] = []       # 参考链接


class SecurityAuditResult(BaseModel):
    passed: bool
    risk_level: str
    issues: List[SecurityIssue]
    summary: Dict[str, int]          # {critical: N, high: N, ...}
    threat_model: Optional[Dict] = None
    recommendations: List[str]


class SecurityAuditor:
    """
    安全审计 Agent
    
    参考大厂安全实践：
    - Amazon: SDL (Security Development Lifecycle) - 每个功能强制安全评审
    - Google: SLSA (Supply-chain Levels for Software Artifacts) - 供应链安全
    - Microsoft: 威胁建模 (STRIDE 框架)
    - Netflix: Paved Road 安全工具链
    - Stripe: 所有代码强制安全扫描，PCI DSS 合规
    
    覆盖 OWASP Top 10:
    A01: 访问控制失效
    A02: 加密失败
    A03: 注入攻击
    A04: 不安全设计
    A05: 安全配置错误
    A06: 组件漏洞
    A07: 认证失效
    A08: 软件数据完整性失效
    A09: 日志监控不足
    A10: SSRF
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
        self.compliance = config.get("compliance", [])  # ["pci-dss", "hipaa", "gdpr"]
    
    def audit(self, code_files: Dict[str, str], dependencies: List[str] = None) -> SecurityAuditResult:
        """
        执行安全审计
        
        Args:
            code_files: {filename: content}
            dependencies: 依赖包列表
        Returns:
            安全审计结果
        """
        issues = []
        
        # 1. SAST - 静态代码分析
        issues.extend(self._static_analysis(code_files))
        
        # 2. 依赖漏洞扫描 (参考 Snyk / Dependabot)
        if dependencies:
            issues.extend(self._dependency_scan(dependencies))
        
        # 3. 密钥/凭证泄露扫描
        issues.extend(self._secret_scan(code_files))
        
        # 4. API 安全检查
        issues.extend(self._api_security_check(code_files))
        
        summary = {s.value: len([i for i in issues if i.severity == s]) for s in SecuritySeverity}
        critical_count = summary.get("critical", 0)
        high_count = summary.get("high", 0)
        passed = critical_count == 0 and high_count == 0
        
        risk_level = (
            "CRITICAL" if critical_count > 0 else
            "HIGH" if high_count > 0 else
            "MEDIUM" if summary.get("medium", 0) > 0 else "LOW"
        )
        
        return SecurityAuditResult(
            passed=passed,
            risk_level=risk_level,
            issues=issues,
            summary=summary,
            threat_model=self._generate_threat_model(code_files),
            recommendations=self._generate_recommendations(issues)
        )
    
    def _static_analysis(self, files: Dict[str, str]) -> List[SecurityIssue]:
        """SAST 静态代码分析"""
        issues = []
        dangerous_patterns = {
            "eval(": ("SEC-001", "代码注入: eval() 使用", SecuritySeverity.CRITICAL,
                      "A03:注入", "eval() 可执行任意代码，极度危险"),
            "shell=True": ("SEC-002", "命令注入: shell=True", SecuritySeverity.HIGH,
                          "A03:注入", "subprocess 使用 shell=True 可能导致命令注入"),
            "pickle.loads": ("SEC-003", "反序列化攻击", SecuritySeverity.HIGH,
                            "A08:软件完整性", "pickle 反序列化不可信数据可执行任意代码"),
            "MD5": ("SEC-004", "弱哈希算法", SecuritySeverity.MEDIUM,
                   "A02:加密失败", "MD5 已被破解，使用 SHA-256 或 bcrypt"),
            "http://": ("SEC-005", "明文 HTTP 传输", SecuritySeverity.MEDIUM,
                       "A02:加密失败", "使用 HTTPS 代替 HTTP"),
        }
        
        for filename, content in files.items():
            for pattern, (issue_id, title, severity, category, desc) in dangerous_patterns.items():
                if pattern in content:
                    line_no = next((i+1 for i, line in enumerate(content.split('\n'))
                                   if pattern in line), None)
                    issues.append(SecurityIssue(
                        id=issue_id, title=title, severity=severity,
                        category=category, description=desc,
                        affected_file=filename, affected_line=line_no,
                        remediation=f"请替换 '{pattern}' 为安全的替代方案",
                        references=[f"https://owasp.org/Top10/{category.split(':')[0]}"]
                    ))
        return issues
    
    def _dependency_scan(self, dependencies: List[str]) -> List[SecurityIssue]:
        """依赖漏洞扫描 (模拟 Snyk/Safety 的检查)"""
        # 已知有漏洞的版本 (示例)
        known_vulnerable = {
            "requests<2.31.0": "CVE-2023-32681 - SSRF 漏洞",
            "cryptography<41.0.0": "CVE-2023-38325 - 加密库漏洞"
        }
        issues = []
        for dep in dependencies:
            for vuln_pattern, desc in known_vulnerable.items():
                pkg = vuln_pattern.split('<')[0]
                if pkg in dep.lower():
                    issues.append(SecurityIssue(
                        id=vuln_pattern, title=f"依赖漏洞: {dep}",
                        severity=SecuritySeverity.HIGH, category="A06:组件漏洞",
                        description=desc, remediation=f"升级 {pkg} 到最新版本",
                        references=["https://pypi.org/project/" + pkg]
                    ))
        return issues
    
    def _secret_scan(self, files: Dict[str, str]) -> List[SecurityIssue]:
        """密钥泄露扫描 (参考 GitHub Secret Scanning / GitLeaks)"""
        issues = []
        secret_patterns = [
            ("sk-", "OpenAI API Key 泄露"),
            ("AKIA", "AWS Access Key 泄露"),
            ("ghp_", "GitHub Personal Token 泄露"),
            ("xoxb-", "Slack Bot Token 泄露"),
        ]
        for filename, content in files.items():
            for pattern, desc in secret_patterns:
                if pattern in content:
                    issues.append(SecurityIssue(
                        id="SEC-SECRET-001",
                        title=f"⛔ 凭证泄露: {desc}",
                        severity=SecuritySeverity.CRITICAL,
                        category="A02:加密失败",
                        description=f"在 {filename} 中检测到可能的 {desc}",
                        affected_file=filename,
                        remediation="立即撤销该密钥，使用环境变量存储: os.environ.get('API_KEY')",
                        references=["https://docs.github.com/en/code-security/secret-scanning"]
                    ))
        return issues
    
    def _api_security_check(self, files: Dict[str, str]) -> List[SecurityIssue]:
        """API 安全检查"""
        issues = []
        for filename, content in files.items():
            # 检查是否有身份认证
            if 'FastAPI' in content or 'APIRouter' in content:
                if 'Depends' not in content and 'Security' not in content:
                    issues.append(SecurityIssue(
                        id="SEC-API-001",
                        title="API 端点缺少身份认证",
                        severity=SecuritySeverity.HIGH,
                        category="A01:访问控制",
                        description="检测到 API 端点但未发现 Depends() 认证装饰器",
                        affected_file=filename,
                        remediation="为 API 路由添加认证依赖: @app.get('/api', dependencies=[Depends(verify_token)])",
                        references=["https://fastapi.tiangolo.com/tutorial/security/"]
                    ))
        return issues
    
    def _generate_threat_model(self, files: Dict[str, str]) -> Dict:
        """
        威胁建模 (Microsoft STRIDE 框架)
        S - Spoofing (欺骗)
        T - Tampering (篡改)
        R - Repudiation (否认)
        I - Information Disclosure (信息泄露)
        D - Denial of Service (拒绝服务)
        E - Elevation of Privilege (权限提升)
        """
        return {
            "framework": "STRIDE",
            "threats": {
                "Spoofing": "风险: 未经验证的 API 调用 | 缓解: JWT 认证",
                "Tampering": "风险: 数据库注入篡改数据 | 缓解: 参数化查询",
                "Repudiation": "风险: 操作无法追踪 | 缓解: 审计日志",
                "Information Disclosure": "风险: API 返回敏感字段 | 缓解: 响应字段过滤",
                "Denial of Service": "风险: 无限制的 API 调用 | 缓解: 限流 Rate Limiting",
                "Elevation of Privilege": "风险: 越权访问其他用户数据 | 缓解: RBAC 权限控制"
            }
        }
    
    def _generate_recommendations(self, issues: List[SecurityIssue]) -> List[str]:
        """生成安全加固建议"""
        recs = [
            "🔐 实施最小权限原则 (Principle of Least Privilege)",
            "🔑 所有敏感配置使用环境变量或 Secret Manager",
            "🛡️ 启用 CSRF 保护 (非 GET 请求)",
            "📋 记录所有安全相关操作的审计日志",
            "🔄 定期轮换 API 密钥和访问令牌",
            "🧪 将安全扫描集成到 CI/CD 流水线"
        ]
        if any(i.severity == SecuritySeverity.CRITICAL for i in issues):
            recs.insert(0, "🚨 存在严重漏洞，必须在上线前修复!")
        return recs
