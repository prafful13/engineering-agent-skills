---
name: go-infra-engineering
description: Idiomatic production Go engineering standards for backend services, distributed systems, Kubernetes controllers (client-go), gRPC, and OpenTelemetry instrumentation.
category: Backend & Infrastructure
tags: [go, golang, concurrency, kubernetes, client-go, grpc, opentelemetry, testing]
---

# Idiomatic Production Go Infrastructure Skill

Use this skill when writing, reviewing, or refactoring Go services, CLIs, Kubernetes controllers, or telemetry/networking tools.

## 1. Idiomatic Structure & Error Handling
- **Accept interfaces, return concrete structs:** Keep interfaces small (1–3 methods) and define them at the consumer package, not the producer.
- **Explicit error wrapping:** Always check and wrap errors with context (`fmt.Errorf("fetch pods in %s: %w", ns, err)`); inspect with `errors.Is` / `errors.As`. Never swallow errors or use `panic` for expected runtime failures.
- **Zero-value usability:** Design structs so their zero value is safe and useful; avoid unnecessary constructor boilerplate unless invariants or channels must be initialized.
- **Minimal dependencies:** Prefer the Go standard library (`net/http`, `context`, `log/slog`, `sync`, `encoding/json`) before pulling external frameworks.

## 2. Concurrency, Context & Graceful Shutdown
- **`context.Context` first:** Pass `ctx context.Context` as the first parameter of every I/O, RPC, or long-running function; respect `ctx.Done()` in loops and `select` blocks.
- **Bounded concurrency:** Never spawn unbounded goroutines per request or item. Use `golang.org/x/sync/errgroup` with `SetLimit(n)` or a bounded worker pool.
- **Channel ownership:** Only the sender closes a channel. Avoid goroutine leaks by ensuring every goroutine has a clear cancellation path via `ctx`.
- **Graceful shutdown:** Trap `SIGINT`/`SIGTERM` via `signal.NotifyContext`, stop accepting new work, drain in-flight HTTP/gRPC requests with a bounded shutdown timeout, and flush telemetry exporters.

## 3. Production Networking, Kubernetes & Observability
- **Never use `http.DefaultClient` in production:** Always construct an explicit `*http.Client` with `Timeout` and tuned `http.Transport` (`MaxIdleConns`, `MaxIdleConnsPerHost`, `IdleConnTimeout`, `ResponseHeaderTimeout`).
- **Kubernetes (`client-go`):** Prefer SharedInformerFactory + Lister local caches + rate-limited Workqueue over polling the API server directly; handle pod-proxy/API calls with bounded concurrency and retry backoff.
- **OpenTelemetry:** Export OTLP/gRPC with bounded batch processors; strip high-cardinality attributes (`k8s.pod.uid`, `process.pid`, raw user IDs) from metrics.
- **Profiling & GC:** Expose `net/http/pprof` on an internal loopback/admin port; understand `GOGC` and `GOMEMLIMIT` in containerized memory-capped environments.

## 4. Testing & CI Verification
- Write **table-driven tests** (`t.Run(tc.name, ...)`) with `httptest.NewServer` or interface mocks so tests run 100% offline and deterministically.
- Always run **`go test -race ./...`** and **`go vet ./...`** (plus `golangci-lint` where configured) before committing.
