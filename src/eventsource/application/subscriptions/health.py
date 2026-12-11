"""
Health check module for subscription management (facade).

Provides comprehensive health checks that incorporate:
- Subscription state and statistics
- Error rates and patterns
- Circuit breaker state
- Retry statistics
- DLQ backlog
- Lag metrics
"""

from __future__ import annotations

from eventsource.application.subscriptions.health_check import (
    HealthCheckConfig,
    HealthCheckResult,
    HealthIndicator,
    HealthStatus,
)
from eventsource.application.subscriptions.health_manager import (
    ManagerHealthChecker,
)
from eventsource.application.subscriptions.health_models import (
    LivenessStatus,
    ManagerHealth,
    ReadinessStatus,
    SubscriptionHealth,
)
from eventsource.application.subscriptions.health_subscription import (
    SubscriptionHealthChecker,
)

__all__ = [
    # Status
    "HealthStatus",
    # Indicators
    "HealthIndicator",
    "HealthCheckResult",
    # Config
    "HealthCheckConfig",
    # Checkers
    "SubscriptionHealthChecker",
    "ManagerHealthChecker",
    # Manager Health API
    "ManagerHealth",
    "SubscriptionHealth",
    "ReadinessStatus",
    "LivenessStatus",
]
