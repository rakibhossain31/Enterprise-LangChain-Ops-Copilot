# Checkout Latency Runbook

Symptoms include elevated p95 latency, payment authorization timeouts, queue backlog, and customer complaints during checkout.

Immediate response steps:
1. Check recent deployments in the checkout and payments services.
2. Compare p95 and p99 latency against the last 24 hour baseline.
3. Inspect payment provider error rate and retry volume.
4. If enterprise customers are affected, classify as SEV-2 or higher.
5. Roll back the most recent risky deployment if error rate increases after release.
6. Open an incident channel and assign the Payments Platform owner.

Long-term prevention includes load testing, circuit breakers, canary deployments, and provider failover drills.
