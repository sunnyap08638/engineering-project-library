# Engineering project library

Standalone tools generated from project recipes. Each project includes a runnable example and fixture tests.

These projects were generated with Codex. Each runs locally with the Python standard library.

- [Build Dependency Scheduler](projects/build-scheduler/) — Computes earliest completion times and the critical path across parallel build tasks, with checks for cycles and missing dependencies.
- [Event Session Analytics](projects/event-sessions/) — Groups unordered events into user sessions with SQLite window functions and reports duration boundaries and event counts.
- [Inventory Reorder Planner](projects/stock-reorder/) — Calculates reorder quantities from demand, supplier lead time, reservations and inbound stock, rounding purchases to full case packs.
- [Return Reason Report](projects/returns-report/) — Groups return records by reason and reports counts, total refund amounts and average refunds.
- [Service Error Budget Analyzer](projects/service-budget/) — Aggregates request windows by service and calculates error-budget burn against a configurable availability target.
