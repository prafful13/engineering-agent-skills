---
name: otel-observability-stack
description: Patterns for instrumenting Python/Go/Java services with OpenTelemetry traces and metrics, synthetic network probing, and Grafana dashboards.
category: Observability & Reliability
tags: [opentelemetry, otel, grafana, prometheus, reliability, synthetic-probing]
---

# OpenTelemetry & Proactive Diagnostics Skill

Use this skill when adding observability, distributed tracing, or synthetic health checks to a service.

## Instrumentation Checklist
1. **Traces & Metrics via OTLP:** Export over OTLP/gRPC to a local or cluster OpenTelemetry Collector (never hardcode vendor-specific SDKs in app logic).
2. **Golden Signals:** Instrument request latency histograms (p50/p95/p99), error rate counters, queue wait time, and cache hit/miss ratios.
3. **Synthetic Probing:** Run periodic lightweight probes (DNS, TCP connect, HTTP health, cache round-trip) to surface latency degradation before user-facing SLO breaches.
4. **Structured Context:** Propagate `trace_id`, `span_id`, `service.name`, `region`, and `cluster` attributes on every span and log line.
