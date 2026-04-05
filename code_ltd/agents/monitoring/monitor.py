"""
Monitoring Agent - 上线监控 Agent
参考: Netflix Chaos Engineering、Stripe 可观测性、Google SRE 黄金指标、Datadog APM
"""

from typing import Optional, Dict, Any, List
from pydantic import BaseModel
from enum import Enum


class AlertSeverity(str, Enum):
    PAGE = "page"           # 立刻叫醒值班工程师 (PagerDuty)
    NOTIFY = "notify"       # Slack/Email 通知
    LOG = "log"             # 记录但不通知


class Alert(BaseModel):
    name: str
    metric: str
    condition: str          # "error_rate > 1%"
    severity: AlertSeverity
    runbook_url: Optional[str] = None   # 故障处理手册


class MonitoringConfig(BaseModel):
    """可观测性配置 (参考 Google SRE)"""
    slo_target: float = 99.9           # SLO 目标 (%)
    error_budget: float = 0.1          # 错误预算 (%)
    latency_p99_ms: int = 500          # P99 延迟阈值
    latency_p50_ms: int = 100          # P50 延迟阈值
    alerts: List[Alert] = []
    dashboards: List[str] = []


class Monitoring:
    """
    上线监控 Agent
    
    参考大厂可观测性体系：
    
    Google SRE "四大黄金信号":
    1. 延迟 (Latency) - 请求的响应时间
    2. 流量 (Traffic) - QPS、TPS
    3. 错误率 (Errors) - HTTP 5xx 比例
    4. 饱和度 (Saturation) - CPU/内存使用率
    
    Netflix 三大支柱:
    - Metrics (指标): Atlas, Spectator
    - Logs (日志): Structured JSON 日志
    - Traces (追踪): Zipkin, Hystrix
    
    Stripe 实践:
    - 每个 API 必须有 SLO
    - 发布必须有 Dashboard 监控
    - Runbook 自动生成
    
    AWS CloudWatch + X-Ray
    Datadog APM (业界标准)
    """
    
    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}
    
    def generate_monitoring_config(self, project_type: str, endpoints: List[str] = None) -> MonitoringConfig:
        """
        生成监控配置
        
        Args:
            project_type: 项目类型
            endpoints: API 端点列表
        Returns:
            监控配置
        """
        alerts = [
            # P0 告警 - 立刻 Page
            Alert(
                name="高错误率",
                metric="http_error_rate_5xx",
                condition="error_rate > 1% for 2m",
                severity=AlertSeverity.PAGE,
                runbook_url="/runbooks/high-error-rate"
            ),
            Alert(
                name="服务宕机",
                metric="service_health",
                condition="health_check fails 3 times in 1m",
                severity=AlertSeverity.PAGE,
                runbook_url="/runbooks/service-down"
            ),
            # P1 告警 - Slack 通知
            Alert(
                name="P99 延迟超阈值",
                metric="http_request_duration_p99",
                condition="p99_latency > 500ms for 5m",
                severity=AlertSeverity.NOTIFY,
                runbook_url="/runbooks/high-latency"
            ),
            Alert(
                name="CPU 使用率过高",
                metric="cpu_usage_percent",
                condition="cpu > 85% for 5m",
                severity=AlertSeverity.NOTIFY,
                runbook_url="/runbooks/high-cpu"
            ),
            Alert(
                name="内存使用率过高",
                metric="memory_usage_percent",
                condition="memory > 90% for 5m",
                severity=AlertSeverity.NOTIFY
            ),
            Alert(
                name="错误预算消耗警告",
                metric="error_budget_remaining",
                condition="error_budget_remaining < 10%",
                severity=AlertSeverity.NOTIFY,
                runbook_url="/runbooks/error-budget"
            ),
            # P3 - 日志记录
            Alert(
                name="依赖服务响应慢",
                metric="downstream_latency",
                condition="downstream_p95 > 200ms",
                severity=AlertSeverity.LOG
            ),
        ]
        
        return MonitoringConfig(
            slo_target=99.9,
            error_budget=0.1,
            latency_p99_ms=500,
            latency_p50_ms=100,
            alerts=alerts,
            dashboards=[
                "服务健康总览 Dashboard",
                "API 性能 Dashboard",
                "错误追踪 Dashboard",
                "SLO / 错误预算 Dashboard"
            ]
        )
    
    def generate_runbooks(self, service_name: str) -> Dict[str, str]:
        """
        生成故障处理手册 (Runbook)
        参考 Stripe 和 Google SRE 的 Runbook 模板
        """
        return {
            "service-down": f"""# Runbook: {service_name} 服务宕机

## 影响
- 用户无法访问服务
- SLO 受损

## 排查步骤
1. 查看服务状态: `kubectl get pods -n {service_name}`
2. 查看日志: `kubectl logs -n {service_name} --tail=100`
3. 检查依赖服务健康状态
4. 查看最近 30 分钟是否有发布

## 恢复操作
- 如果是 OOM: `kubectl rollout restart deployment/{service_name}`
- 如果是发布问题: `kubectl rollout undo deployment/{service_name}`
- 如果是依赖故障: 开启降级模式 (Circuit Breaker)

## 升级路径
15 分钟内无法恢复 → 通知 On-call Manager
""",
            "high-error-rate": f"""# Runbook: {service_name} 高错误率

## 排查步骤
1. 查看错误日志: Kibana / Datadog 搜索 `service:{service_name} level:error`
2. 确认错误类型 (4xx 还是 5xx?)
3. 检查是否关联最近发布
4. 检查数据库连接池状态

## 常见原因
- 数据库连接超时
- 下游服务响应慢
- 配置错误
"""
        }
    
    def generate_observability_code(self, framework: str = "fastapi") -> str:
        """
        生成可观测性代码 (Metrics + Logging + Tracing)
        参考 Datadog APM + OpenTelemetry 标准
        """
        if framework == "fastapi":
            return '''"""可观测性集成 - 参考 Google SRE 四大黄金信号"""
import time
import logging
import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
from prometheus_client import Counter, Histogram, generate_latest
import structlog

# 结构化日志 (参考 Stripe 的 JSON 日志实践)
structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()  # 结构化 JSON，方便 ELK 索引
    ]
)
logger = structlog.get_logger()

# Prometheus 指标 (Google SRE 四大黄金信号)
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"]
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency",
    ["method", "endpoint"],
    buckets=[.005, .01, .025, .05, .1, .25, .5, 1, 2.5, 5]  # SLO 阈值桶
)
ERROR_RATE = Counter(
    "http_errors_total",
    "Total HTTP errors",
    ["method", "endpoint", "error_type"]
)

app = FastAPI()

@app.middleware("http")
async def observability_middleware(request: Request, call_next):
    """统一可观测性中间件 - 记录延迟、状态、追踪ID"""
    trace_id = str(uuid.uuid4())
    start_time = time.time()
    
    # 注入 Trace ID
    request.state.trace_id = trace_id
    
    try:
        response: Response = await call_next(request)
        duration = time.time() - start_time
        
        # 记录指标
        REQUEST_COUNT.labels(
            method=request.method,
            endpoint=request.url.path,
            status=response.status_code
        ).inc()
        REQUEST_LATENCY.labels(
            method=request.method,
            endpoint=request.url.path
        ).observe(duration)
        
        # 结构化日志
        logger.info(
            "http_request",
            trace_id=trace_id,
            method=request.method,
            path=request.url.path,
            status=response.status_code,
            duration_ms=round(duration * 1000, 2)
        )
        
        # 追踪头
        response.headers["X-Trace-ID"] = trace_id
        response.headers["X-Request-Duration"] = str(round(duration * 1000, 2))
        return response
        
    except Exception as e:
        duration = time.time() - start_time
        ERROR_RATE.labels(
            method=request.method,
            endpoint=request.url.path,
            error_type=type(e).__name__
        ).inc()
        logger.error(
            "http_request_error",
            trace_id=trace_id,
            path=request.url.path,
            error=str(e),
            duration_ms=round(duration * 1000, 2)
        )
        raise

@app.get("/metrics")
async def metrics():
    """Prometheus 指标端点 (Grafana 抓取)"""
    return Response(generate_latest(), media_type="text/plain")

@app.get("/health")
async def health():
    """健康检查端点 (K8s liveness probe)"""
    return {"status": "healthy", "version": "1.0.0"}

@app.get("/ready")  
async def ready():
    """就绪检查端点 (K8s readiness probe)"""
    # TODO: 检查数据库连接等依赖
    return {"status": "ready"}
'''
        return "# 暂不支持该框架"
    
    def generate_slo_config(self, service_name: str) -> Dict[str, Any]:
        """
        生成 SLO 配置 (参考 Google SRE Workbook)
        
        SLI (Service Level Indicator): 实际度量值
        SLO (Service Level Objective): 目标值
        SLA (Service Level Agreement): 对外承诺
        """
        return {
            "service": service_name,
            "slos": [
                {
                    "name": "可用性",
                    "sli": "成功请求数 / 总请求数",
                    "target": "99.9%",
                    "window": "30天滚动窗口",
                    "error_budget": "43.8 分钟/月"
                },
                {
                    "name": "延迟 P99",
                    "sli": "99% 请求在 500ms 内完成",
                    "target": "99%",
                    "window": "30天滚动窗口"
                },
                {
                    "name": "吞吐量",
                    "sli": "成功处理的业务请求数",
                    "target": "> 100 QPS",
                    "window": "1小时窗口"
                }
            ],
            "error_budget_policy": {
                "< 50%": "正常迭代",
                "< 10%": "暂停非紧急发布，专注可靠性",
                "耗尽": "冻结所有发布，全力修复"
            }
        }
