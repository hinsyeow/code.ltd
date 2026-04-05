<div align="center">

<h1>⚡ code.ltd</h1>

<p><strong>AI Agent 驱动的全栈软件开发引擎</strong></p>

<p>从一句话需求，到生产级代码上线 —— 全程无需人工干预</p>

<p>
  <a href="https://github.com/hinsyeow/code.ltd/actions">
    <img src="https://img.shields.io/badge/build-passing-brightgreen?style=flat-square" alt="Build Status">
  </a>
  <a href="https://pypi.org/project/code-ltd/">
    <img src="https://img.shields.io/badge/python-3.11%2B-blue?style=flat-square" alt="Python Version">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License">
  </a>
  <img src="https://img.shields.io/badge/version-0.1.0--alpha-orange?style=flat-square" alt="Version">
  <img src="https://img.shields.io/badge/LangChain-0.3%2B-purple?style=flat-square" alt="LangChain">
  <img src="https://img.shields.io/badge/coverage-80%25%2B-brightgreen?style=flat-square" alt="Coverage">
</p>

<p>
  <a href="#-快速开始">快速开始</a> ·
  <a href="#-核心原理">核心原理</a> ·
  <a href="#-完整工作流">工作流</a> ·
  <a href="#-最佳实践">最佳实践</a> ·
  <a href="#-核心模块">核心模块</a> ·
  <a href="#-配置说明">配置</a> ·
  <a href="#-路线图">路线图</a>
</p>

</div>

---

## 🧭 项目简介

**code.ltd** 是一个由 9 个 AI Agent 协同驱动的软件开发自动化引擎。它将 Google、Amazon、Meta、Netflix、Stripe 等顶级公司沉淀的研发最佳实践，固化为一条完整的、可自我校验的流水线。

你只需要用自然语言描述需求，剩下的全部交给 Agent：

```
"帮我开发一个支持 OAuth 登录的用户管理系统"
        ↓
[产品定义] → [需求分析] → [技术设计] → [代码生成]
        ↓
[代码审查] → [安全审计] → [测试验证] → [部署上线] → [持续监控]
```

### 与传统开发工具的区别

| 能力 | GitHub Copilot | Cursor | code.ltd |
|------|:-:|:-:|:-:|
| 单行/函数补全 | ✅ | ✅ | ✅ |
| 需求 → 完整项目 | ❌ | 部分 | ✅ |
| 内置设计评审 | ❌ | ❌ | ✅ |
| 内置安全审计 | ❌ | ❌ | ✅ |
| 灰度部署配置 | ❌ | ❌ | ✅ |
| SLO/监控自动生成 | ❌ | ❌ | ✅ |
| 全流程质量门禁 | ❌ | ❌ | ✅ |

---

## 🗺️ 完整工作流

参考大厂最佳实践的 **9 阶段**研发流水线，每个阶段都有明确的产出物和质量门禁：

```
用户需求 (自然语言)
    │
    ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 0 │ 产品定义  ·  参考 Amazon "Working Backwards"       │
│          │  产出物: PR/FAQ 文档 + PRD + RICE 优先级矩阵        │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 1 │ 需求分析  ·  参考 Google PRD 流程                  │
│          │  产出物: 技术规格文档 + 功能边界 + 技术选型建议      │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 2 │ 技术设计评审  ·  参考 Google Design Doc 文化       │
│          │  产出物: Design Doc + 8 项评审清单 + STRIDE 威胁模型│
│          │  ⚠️  质量门禁：评审不通过 → 强制打回重新设计         │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 3 │ 代码生成  ·  AI Coding                            │
│          │  产出物: 完整项目代码 + Dockerfile + 依赖清单        │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 4 │ 代码审查  ·  参考 Google CR 规范 + Meta Phabricator│
│          │  产出物: BLOCKER / MAJOR / MINOR / NIT 分级报告    │
│          │  ⚠️  质量门禁：有 BLOCKER → 强制返回 Phase 3 修改   │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 5 │ 安全审计  ·  参考 Amazon SDL + OWASP Top 10        │
│          │  产出物: SAST 报告 + CVE 扫描 + 密钥泄露检测        │
│          │  ⛔  质量门禁：发现 CRITICAL → 强制阻塞，禁止上线    │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 6 │ 测试验证  ·  参考 Google Testing Trophy            │
│          │  产出物: 单元测试 + 集成测试 + E2E + 覆盖率报告     │
│          │  ⚠️  质量门禁：覆盖率 < 80% → 阻塞发布              │
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 7 │ 部署上线  ·  参考 Netflix CI/CD + Amazon 蓝绿部署  │
│          │  产出物: K8s 配置 + 灰度计划 (5→20→50→100%) + 回滚条件│
└─────────────────────────┬────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────────────────┐
│  PHASE 8 │ 上线监控  ·  参考 Google SRE + Stripe 可观测性     │
│          │  产出物: Prometheus 配置 + SLO 定义 + Runbook 文档  │
│          │  ⚠️  质量门禁：错误预算耗尽 → 冻结新功能发布         │
└──────────────────────────────────────────────────────────────┘
                          │
                          ▼
                   🎉 上线成功
```

---

## 🔩 核心模块

### Phase 0 — Product Manager Agent

> 参考 **Amazon "Working Backwards"** 产品开发哲学

在任何技术工作开始之前，先回答「为什么要做」：

| 产出物 | 说明 |
|--------|------|
| **PR/FAQ 文档** | 假设产品已发布后的新闻稿 + 用户 FAQ，验证产品价值假设 |
| **PRD 文档** | 用户故事 (As a / I want / So that)、验收标准、OKR 对齐 |
| **RICE 优先级矩阵** | Reach × Impact × Confidence ÷ Effort，量化功能优先级 |

```python
from code_ltd.agents.product.manager import ProductManager

pm = ProductManager()
pr_faq = pm.write_pr_faq("用户管理系统，支持 OAuth 登录")
prd = pm.write_prd(pr_faq)
```

---

### Phase 1 — Requirements Analyzer Agent

> 参考 **Google** 技术规格文档流程

将 PRD 转化为工程可执行的技术规格：

- 功能性需求 / 非功能性需求拆分
- 技术选型建议（框架/数据库/缓存）
- API 接口边界定义
- 数据模型草图

---

### Phase 2 — Design Reviewer Agent

> 参考 **Google Design Doc** 文化：先写设计文档，再写代码

生成标准设计文档并进行自动评审：

**设计文档结构：**
```
1. 背景与动机
2. 目标 & 非目标 (Out of Scope)
3. 系统设计方案
4. 替代方案及放弃原因
5. 安全考量 (STRIDE 威胁建模)
6. 可观测性设计
7. 迁移/回滚计划
8. 开放性问题
```

**8 项自动评审清单：**
- ✅ 是否定义了明确的 SLO 指标
- ✅ 是否考虑了数据库索引策略
- ✅ 是否有 API 版本控制策略
- ✅ 是否覆盖了认证与授权机制
- ✅ 是否有异常处理与熔断设计
- ✅ 是否考虑了水平扩展场景
- ✅ 是否规划了数据备份与恢复
- ✅ 是否有灰度/回滚方案

---

### Phase 3 — Code Generator Agent

> 采用 **AI Coding** 最佳实践，支持 OpenAI / Anthropic / 本地模型

根据设计文档生成生产级代码，产出物包括：

- 完整项目代码（按 Clean Architecture 分层）
- `Dockerfile` + `docker-compose.yml`
- `requirements.txt` / `package.json`
- 环境变量模板 `.env.example`
- API 文档（OpenAPI 3.0）

---

### Phase 4 — Code Reviewer Agent

> 参考 **Google Code Review 规范** 与 **Meta Phabricator** 流程

对生成代码进行四级分类审查：

| 级别 | 含义 | 处理方式 |
|------|------|---------|
| 🔴 **BLOCKER** | 阻止合并的严重问题（安全漏洞、逻辑错误） | 强制返回修改 |
| 🟠 **MAJOR** | 重要问题（性能隐患、可维护性差） | 建议修改 |
| 🟡 **MINOR** | 轻微问题（代码风格、命名不规范） | 记录备注 |
| ⚪ **NIT** | 细节建议（格式、注释补充） | 可选改进 |

审查维度：安全性 · 性能 · 可读性 · 测试覆盖率 · 错误处理

---

### Phase 5 — Security Auditor Agent

> 参考 **Amazon Security Development Lifecycle (SDL)** + **OWASP Top 10**

三重安全扫描机制：

```
SAST 静态分析
  └─ SQL 注入 / XSS / 命令注入 / 路径穿越 / SSRF

依赖漏洞扫描
  └─ CVE 数据库匹配 / 版本过期检测 / License 合规

密钥与凭证检测
  └─ 硬编码密码 / API Key / 私钥文件 / .env 泄露
```

风险等级：`CRITICAL → HIGH → MEDIUM → LOW → INFO`

> ⛔ 发现任何 `CRITICAL` 级问题，流水线强制中止，禁止上线。

---

### Phase 6 — Test Runner Agent

> 参考 **Google Testing Trophy** 测试分层策略

| 测试类型 | 覆盖目标 | 最低要求 |
|---------|---------|---------|
| 单元测试 (Unit) | 函数/模块级别 | 80% 行覆盖率 |
| 集成测试 (Integration) | 服务间交互、数据库 | 核心链路 100% |
| E2E 测试 | 用户关键路径 | 主场景全覆盖 |

自动生成测试代码，并输出覆盖率报告（HTML + JSON）。

---

### Phase 7 — Deployer Agent

> 参考 **Netflix Spinnaker** 持续交付 + **Amazon** 蓝绿部署策略

生成完整部署方案：

```yaml
# 自动生成的灰度发布计划
canary_stages:
  - weight: 5%   # 灰度第一批：观察 15 分钟
  - weight: 20%  # 灰度第二批：观察 30 分钟
  - weight: 50%  # 灰度第三批：观察 1 小时
  - weight: 100% # 全量发布

rollback_conditions:
  - error_rate > 1%
  - p99_latency > 2000ms
  - success_rate < 99%
```

支持：本地 / Docker / Kubernetes / 云原生

---

### Phase 8 — Monitoring Agent

> 参考 **Google SRE** 四大黄金信号 + **Stripe** 可观测性体系

自动生成完整的可观测性配置：

**四大黄金信号监控：**

| 信号 | 指标 | 告警阈值 |
|------|------|---------|
| **延迟 (Latency)** | P50 / P95 / P99 | P99 > 500ms |
| **流量 (Traffic)** | RPS / QPS | 突增 > 200% |
| **错误率 (Errors)** | 5xx 比例 | > 1% |
| **饱和度 (Saturation)** | CPU / 内存 / 磁盘 | > 85% |

**SLO 定义：**
```yaml
availability_slo: 99.9%      # 每月停机 ≤ 43 分钟
latency_slo: p99 < 500ms     # 99% 请求在 500ms 内响应
error_budget: 0.1%           # 错误预算
```

自动生成：Prometheus 配置 · Grafana Dashboard · PagerDuty 告警规则 · Runbook 文档

---

## 🧠 核心原理

### 系统架构

code.ltd 的核心架构分为三层：

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface Layer                    │
│         (Python SDK / CLI / WorkBuddy Skill)          │
└─────────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│              Workflow Engine Layer                      │
│    (CodeLtdEngine: 流水线调度 + 质量门禁)              │
└─────────────────────────┬───────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   Agent Layer (9 个 Agent)               │
│  ├─ Product Manager    ├─ Requirements Analyzer          │
│  ├─ Design Reviewer  ├─ Code Generator              │
│  ├─ Code Reviewer   ├─ Security Auditor            │
│  ├─ Test Runner    ├─ Deployer                    │
│  └─ Monitoring                                      │
└─────────────────────────────────────────────────────────────┘
```

### 流水线调度原理

`CodeLtdEngine` 是整个系统的核心调度器：

```python
class CodeLtdEngine:
    def run(self, requirement: str, skip_phases: list = None) -> PipelineResult:
        """
        串行执行 9 个 Agent，每个 Agent 的输出作为下一个 Agent 的输入
        关键：每一阶段结束后检查质量门禁，不通过则立即返回
        """
        # 1. 调用 Agent
        output = agent.execute(input)
        
        # 2. 检查质量门禁
        if not self.check_quality_gate(agent, output):
            return PipelineResult(blocked=True)
        
        # 3. 传递给下一个 Agent
        return self.run_next_phase(output)
```

**质量门禁机制：** 每一阶段都有明确的"通过/失败"判定标准，发现问题立即阻塞流水线，避免问题流入下一阶段。

### Agent 协作模式

每个 Agent 都是一个**独立的功能单元**，但通过标准化的接口协作：

```python
class BaseAgent(Protocol):
    """所有 Agent 必须实现的接口"""
    def execute(self, input_data: Any) -> AgentOutput:
        ...
    
    def validate(self, output: AgentOutput) -> ValidationResult:
        """自检：确保输出符合下一阶段的输入要求"""
        ...
```

这种设计使得新增 Agent 或替换现有 Agent 非常容易。

---

## 💡 最佳实践

### 场景一：快速验证想法

当你有一个想法想快速验证时，可以跳过非必要阶段：

```python
from code.ltd.core import CodeLtdEngine

engine = CodeLtdEngine()

# 快速验证模式：跳过设计、审查、审��，直接看代码
result = engine.run(
    "帮我写一个计算斐波那契数列的 API",
    skip_phases=["product", "design", "code_review", "security", "testing"]
)

# 查看生成的代码
for filename, content in result.generated_code["files"].items():
    print(f"=== {filename} ===")
    print(content)
```

**适用场景：** 技术原型验证、学习新框架、快速输出代码片段

---

### 场景二：生产级项目开发

完整的生产级流水线，确保代码质量：

```python
from code.ltd.core import CodeLtdEngine
from code.ltd.config import ProductionConfig

# 生产级配置
engine = CodeLtdEngine(config=ProductionConfig(
    model="gpt-4o",
    deployment_target="kubernetes",
    cloud_provider="aws",
    min_test_coverage=80,
    compliance=["gdpr", "soc2"],
    availability_slo=99.9,
    latency_p99_ms=500,
))

# 完整流水线（默认包含所有 9 个阶段）
result = engine.run("""
    开发一个电商后端系统：
    - 用户模块：注册、登录、JWT 鉴权
    - 商品模块：CRUD、分类、搜索
    - 订单模块：下单、支付、发货状态
    - 统计模块：销量、转化率报表
""")

if result.success:
    # 部署配置
    print(f"镜像: {result.deployment['image']}")
    print(f"K8s 配置: {result.deployment['k8s_manifest']}")
    
    # 监控面板
    print(f"Prometheus: {result.monitoring['prometheus_config']}")
    print(f"Grafana: {result.monitoring['grafana_dashboard']}")
else:
    # 查看在哪一阶段被阻塞
    print(f"阶段: {result.phase}")
    print(f"原因: {result.blocked_reason}")
```

**适用场景：** 正式项目开发、需要上线的代码

---

### 场景三：增量功能开发

为已有项目添加新功能：

```python
# 已有项目，新需求
result = engine.run("""
    在现有电商系统中新增"优惠券"模块：
    - 优惠券类型：满减券、折扣券、直减券
    - 领取、发放、限制使用
    - 与订单结算集成
""")

# 查看增量文件
new_files = result.generated_code["files"]
for f in new_files:
    if "coupon" in f:
        print(f"新增: {f}")
        print(new_files[f])
```

**适用场景：** 已有项目迭代、添加新功能模块

---

### 场景四：安全敏感型项目

启用严格的安全审计：

```python
engine = CodeLtdEngine(config={
    "model": "gpt-4o",
    "security_block_level": "high",  # HIGH 及以上都会阻塞
    "compliance": ["gdpr", "hipaa", "pci-dss"],
})

result = engine.run("开发一个支付系统")

# 如果安全审计不通过
if not result.success and result.phase == "security":
    print(f"发现 {len(result.security_audit['critical'])} 个严重漏洞")
    for issue in result.security_audit["critical"]:
        print(f"  - {issue}")
```

**适用场景：** 金融、医疗、支付等安全敏感型项目

---

### 场景五：分步调试

当某阶段出现问题时，单独调试该阶段：

```python
engine = CodeLtdEngine()

# 只运行 Phase 0: 产品定义
pr_doc = engine.run_step("product", "开发一个 Todo List")

# 只运行 Phase 2: 技术设计（跳过前面的）
design = engine.run_step("design", pr_doc["requirements"])

# 只运行 Phase 3: 代码生成
code = engine.run_step("codegen", design)

# 查看审查结果（但不阻塞）
review = engine.run_step("code_review", code)
print(f"发现 {len(review['blockers'])} 个阻塞问题")
```

**适用场景：** 调试、逐步迭代、问题定位

---

## 🚀 快速开始

### 安装

```bash
# 从源码安装
git clone https://github.com/hinsyeow/code.ltd
cd code.ltd
pip install -e .

# 或 pip 安装（即将上线）
pip install code-ltd
```

### 最简使用

```python
from code_ltd.core.engine import CodeLtdEngine

engine = CodeLtdEngine()
result = engine.run("帮我开发一个用户管理系统，支持 JWT 鉴权")

if result.success:
    print("✅ 开发完成！")
    print(result.deployment)    # 部署配置
    print(result.monitoring)    # 监控配置
else:
    print(f"⛔ 被质量门禁阻塞: {result.blocked_reason}")
```

### 单步执行

```python
engine = CodeLtdEngine()

# 仅执行某一个阶段
design = engine.run_step("design", "用户管理系统需求文档...")
code   = engine.run_step("codegen", design)
review = engine.run_step("code_review", code)
```

### 跳过特定阶段（调试用）

```python
result = engine.run(
    requirement="用户管理系统",
    skip_phases=["product", "design"]  # 跳过产品定义和设计评审
)
```

---

## ⚙️ 配置说明

### 基础配置

```python
from code_ltd.core.engine import CodeLtdEngine

engine = CodeLtdEngine(config={
    # LLM 配置
    "model": "gpt-4o",                    # 默认大模型
    "temperature": 0.2,                   # 生成温度
    "max_tokens": 8192,

    # 部署配置
    "deployment_target": "kubernetes",    # local | docker | kubernetes | cloud
    "cloud_provider": "aws",              # aws | gcp | azure

    # 合规配置
    "compliance": ["gdpr", "soc2"],       # 启用合规检查

    # 质量标准
    "min_test_coverage": 80,              # 最低测试覆盖率 (%)
    "security_block_level": "critical",   # 阻塞发布的最低安全等级

    # SLO 配置
    "availability_slo": 99.9,
    "latency_p99_ms": 500,
})
```

### 环境变量

```bash
# .env
OPENAI_API_KEY=sk-...            # OpenAI API Key
ANTHROPIC_API_KEY=sk-ant-...     # 或使用 Claude
CODE_LTD_LOG_LEVEL=INFO          # 日志级别
CODE_LTD_WORKSPACE=./workspace   # 工作目录
```

### 使用 WorkBuddy Skill 模式

项目内置 `skills/SKILL.md`，可直接作为 WorkBuddy Skill 加载，在 IDE 内通过自然语言触发完整开发流水线。

---

## 📁 项目结构

```
code.ltd/
├── README.md                        # 项目说明（本文件）
├── pyproject.toml                   # 项目元信息与依赖
│
├── code_ltd/                        # 核心代码包
│   ├── __init__.py
│   │
│   ├── core/
│   │   └── engine.py                # 工作流调度引擎 (CodeLtdEngine)
│   │
│   └── agents/                      # 9 个 AI Agent
│       ├── product/
│       │   └── manager.py           # Phase 0: PR/FAQ + PRD + RICE
│       ├── requirements/
│       │   └── analyzer.py          # Phase 1: 需求分析
│       ├── design_review/
│       │   └── reviewer.py          # Phase 2: Design Doc + 评审清单
│       ├── codegen/
│       │   └── generator.py         # Phase 3: 代码生成
│       ├── code_review/
│       │   └── reviewer.py          # Phase 4: BLOCKER/MAJOR/MINOR/NIT
│       ├── security/
│       │   └── auditor.py           # Phase 5: SAST + CVE + 密钥扫描
│       ├── testing/
│       │   └── runner.py            # Phase 6: 单元/集成/E2E 测试
│       ├── deployment/
│       │   └── deployer.py          # Phase 7: K8s + 灰度发布
│       └── monitoring/
│           └── monitor.py           # Phase 8: SLO + 告警 + Runbook
│
├── skills/
│   └── SKILL.md                     # WorkBuddy Skill 定义文件
│
└── workflows/
    └── codegen.yaml                 # 工作流流程编排配置
```

---

## 🏢 大厂实践来源

| Agent | 参考公司 | 核心实践 | 关键文献 |
|-------|---------|---------|---------|
| Product Manager | **Amazon** | Working Backwards | [Working Backwards by Bryar & Carr](https://www.amazon.com/Working-Backwards) |
| Design Reviewer | **Google** | Design Doc 文化 | [Google Engineering Practices](https://google.github.io/eng-practices/) |
| Code Reviewer | **Google / Meta** | CR 规范、Phabricator | [Google CR Guide](https://google.github.io/eng-practices/review/) |
| Security Auditor | **Amazon** | Security Development Lifecycle | [OWASP Top 10](https://owasp.org/Top10/) |
| Test Runner | **Google** | Testing Trophy | [Google Testing Blog](https://testing.googleblog.com/) |
| Deployer | **Netflix** | Spinnaker 灰度发布 | [Netflix Tech Blog](https://netflixtechblog.com/) |
| Monitoring | **Google SRE / Stripe** | 四大黄金信号 | [Google SRE Book](https://sre.google/sre-book/table-of-contents/) |

---

## 🛡️ 质量门禁总览

流水线内置 5 道强制质量门禁，任意一道不通过则自动阻塞：

| # | 门禁 | 标准 | 不通过后果 |
|---|------|------|-----------|
| 1 | 设计评审 | 8 项检查全部通过 | 打回，重新设计 |
| 2 | 代码审查 | 零 BLOCKER 问题 | 打回，重新生成代码 |
| 3 | 安全审计 | 零 CRITICAL 漏洞 | 强制阻塞，禁止上线 |
| 4 | 测试覆盖率 | ≥ 80% 行覆盖率 | 阻塞发布 |
| 5 | SLO 错误预算 | 错误预算剩余 > 0 | 冻结新功能发布 |

---

## 🗺️ 路线图

**v0.1 (当前) — Alpha**
- [x] 9 阶段完整工作流架构
- [x] 各 Agent 核心逻辑实现
- [x] 质量门禁机制
- [x] WorkBuddy Skill 集成

**v0.2 — Beta**
- [ ] Web UI 控制台（实时查看流水线进度）
- [ ] 支持多 LLM 后端（Claude / Gemini / 本地 Ollama）
- [ ] GitHub / GitLab 集成（自动开 PR）
- [ ] 结果持久化（SQLite / PostgreSQL）

**v0.3 — Stable**
- [ ] 多语言支持（TypeScript / Go / Java 项目生成）
- [ ] 插件系统（自定义 Agent 扩展）
- [ ] 团队协作模式（多人 Review 工作流）
- [ ] CLI 工具 (`code-ltd run "需求描述"`)

**v1.0 — Production**
- [ ] 云服务版本（SaaS API）
- [ ] 企业私有化部署方案
- [ ] 与 Jira / Linear / Notion 集成

---

## 🤝 贡献指南

欢迎提交 PR！请遵循以下流程（本项目正在以自身的工作流开发自身）：

```bash
# 1. Fork & Clone
git clone https://github.com/your-name/code.ltd
cd code.ltd

# 2. 创建特性分支
git checkout -b feat/your-feature-name

# 3. 安装开发依赖
pip install -e ".[dev]"

# 4. 提交代码（请确保通过 ruff 检查）
ruff check .
ruff format .
pytest tests/ --cov=code_ltd --cov-report=term-missing

# 5. 提交 PR
```

**提交信息规范（Conventional Commits）：**

```
feat: 新增 monitoring agent 的 Runbook 自动生成功能
fix: 修复 security auditor 误报 SQL 注入的问题
docs: 更新 README 安装指南
refactor: 重构 engine.py 流水线调度逻辑
test: 为 code_review agent 添加单元测试
```

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

<div align="center">

**code.ltd** — *让每一行代码都经历大厂级别的审阅*

</div>
