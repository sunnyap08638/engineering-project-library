# Engineering project library

Standalone tools generated from project recipes. Each project includes a runnable example and fixture tests.

These projects were generated with Codex. Each runs locally with the Python standard library.


## Algorithms and optimization

- [Connected Component Inventory](projects/component-clusters/) — Groups a device inventory into connected components, including isolated devices.
- [Minimum Cable Layout](projects/spanning-network/) — Selects minimum-cost cable links for a connected site plan using Kruskal's algorithm.
- [Prefix Directory Index](projects/prefix-directory/) — Builds a trie of directory names and returns alphabetical suggestions for a prefix.
- [Spelling Candidate Ranker](projects/edit-distance/) — Ranks spelling candidates by Levenshtein distance using a rolling dynamic-programming row.
- [Stock Cutting Optimizer](projects/stock-cutting/) — Chooses a maximum-value combination of repeatable cuts for a fixed stock length.
- [Transit Route Pathfinder](projects/transit-shortest-path/) — Finds a minimum-duration route through a directed transit graph using Dijkstra's algorithm.
- [Volunteer Shift Matcher](projects/assignment-matcher/) — Assigns volunteers to eligible single-person shifts using augmenting paths to maximize filled shifts.
- [Warehouse Aisle Distance Map](projects/grid-wavefront/) — Computes the shortest walkable distance from any loading dock to every aisle cell.
- [Weighted Booking Optimizer](projects/weighted-bookings/) — Finds the highest-value set of nonoverlapping bookings with weighted interval scheduling.

## Applied computing and embedded systems

- [Deterministic Stratified Splitter](projects/stratified-partition/) — Creates reproducible per-class train and test partitions using stable item hashes.
- [Finite Automaton Trace Viewer](projects/dfa-trace/) — Traces a deterministic finite automaton over symbol sequences and reports the first undefined transition.
- [First Fit Memory Arena](projects/heap-layout/) — Simulates first-fit allocations, frees and adjacent free-block coalescing in a bounded memory arena.
- [Missing Reading Interpolator](projects/series-interpolation/) — Fills interior missing sensor readings using linear interpolation on actual timestamps.
- [Postfix Expression Evaluator](projects/stack-expression/) — Evaluates postfix arithmetic expressions with exact rational numbers and reports malformed stack operations.
- [Shared Meeting Availability](projects/calendar-free-time/) — Finds common free intervals by clipping and merging attendees' busy times inside a search window.
- [TF-IDF Document Retriever](projects/lexical-retrieval/) — Ranks documents using token frequency and smoothed inverse document frequency for query terms.
- [Telemetry Frame Checksum Reader](projects/frame-crc/) — Checks the declared payload size and CRC-32 of hex-encoded telemetry frames.
- [Thermostat Hysteresis Replay](projects/hysteresis-replay/) — Simulates a two-threshold thermostat and records state changes across a temperature trace.

## Backend and distributed systems

- [Circuit Breaker Replay](projects/circuit-replay/) — Replays a service failure trace through closed, open and half-open circuit states.
- [Distributed Event Clock](projects/lamport-clock/) — Assigns Lamport timestamps to local, send and receive events in a synthetic distributed trace.
- [Earliest Available Worker Dispatcher](projects/worker-dispatch/) — Schedules arriving tasks on the earliest available worker and measures queue delays.
- [Idempotent Request Ledger](projects/idempotency-replay/) — Classifies retried API requests as new, replayed or conflicting using a canonical JSON payload fingerprint.
- [LRU Cache Replay](projects/lru-cache/) — Replays an access trace against a bounded LRU cache and reports hits, misses and evictions.
- [Rendezvous Shard Placement](projects/rendezvous-shards/) — Maps keys to shards and reports which keys move after a shard membership change.
- [Replica Counter Merge](projects/replica-counter/) — Merges grow-only counter replicas component by component and computes their converged value.
- [Round Robin CPU Scheduler](projects/round-robin-cpu/) — Simulates preemptive CPU scheduling and reports completed time slices and per-task waiting time.
- [Token Bucket Traffic Simulator](projects/token-bucket/) — Simulates burst capacity and sustained request admission with a deterministic token bucket.

## Commerce and accounting

- [Department Budget Variance](projects/budget-variance/) — Compares departmental budgets with actual spending and includes departments present in only one ledger.
- [Effective-Date Price Lookup](projects/effective-prices/) — Resolves the latest eligible historical price for each order line and flags missing prices.
- [Invoice Payment Reconciliation](projects/invoice-matcher/) — Reconciles invoice totals with partial payments and reports unpaid or overpaid balances in cents.
- [Journal Balance Checker](projects/ledger-balance/) — Flags journal entries whose debit and credit totals differ.
- [Market Basket Pairs](projects/basket-affinity/) — Counts product pairs purchased together across distinct shopping baskets.
- [Ordered Checkout Funnel](projects/cart-funnel/) — Counts sessions reaching cart and checkout after a recorded product view.
- [Shared Cost Allocator](projects/cost-allocation/) — Apportions a shared integer-cent cost by usage weight and distributes leftover cents by largest remainder.
- [Signup Cohort Retention](projects/cohort-return/) — Measures next-month activity by signup cohort with distinct-user counts.
- [Split Shipment Tracker](projects/fulfillment-split/) — Finds open order lines by reconciling ordered units with quantities shipped across multiple dispatches.
- [Supplier Delivery Scorecard](projects/supplier-delivery/) — Scores vendors on on-time deliveries and positive lateness across completed shipments.

## Data engineering and product analytics

- [Activity Streak Finder](projects/weekly-streaks/) — Identifies uninterrupted runs of active weeks for each account.
- [Conversion Touch Attribution](projects/attribution-touch/) — Links each conversion to its most recent eligible channel touch within a lookback window.
- [Dimension Validity Builder](projects/dimension-history/) — Builds effective intervals for dimension attributes and collapses consecutive repeated values.
- [Event Sequence Gap Audit](projects/sequence-holes/) — Finds missing ranges in partitioned event sequences and reports the number of absent IDs.
- [Experiment Conversion Summary](projects/experiment-lift/) — Compares observed conversion rates with the control arm and reports percentage-point differences.
- [Record Survivorship Resolver](projects/source-survivorship/) — Selects a canonical record per entity using source priority, recency and a stable record identifier.
- [Reference Integrity Audit](projects/orphan-keys/) — Reports child records whose parent keys are absent from a reference dataset.
- [Snapshot Change Capture](projects/snapshot-diff/) — Classifies inserted, deleted and modified keys between two dataset snapshots.
- [Subscription Revenue Movements](projects/subscription-movement/) — Classifies recurring revenue transitions as new, expansion, contraction or churn.
- [Upstream Dataset Lineage](projects/dataset-lineage/) — Traces direct and transitive upstream dependencies for requested datasets.

## Developer tools and data formats

- [CSV Contract Validator](projects/csv-contract/) — Validates CSV headers, required values and integer fields and reports failing record numbers.
- [Compression Budget Comparator](projects/gzip-inspector/) — Compares UTF-8 payload sizes with reproducible gzip output and tests a caller-supplied byte budget.
- [Executable Line Coverage Merger](projects/line-coverage/) — Merges executed lines across test shards and lists uncovered executable lines per file.
- [HTML Heading Outline Audit](projects/html-outline/) — Extracts document headings, normalizes nested text and flags skipped heading levels.
- [JSON Field Type Profiler](projects/schema-fingerprint/) — Profiles top-level fields across JSON records and reports observed types and missing-value counts.
- [JSON Pointer Resolver](projects/json-pointer/) — Resolves escaped JSON Pointer paths across arrays and objects and reports missing paths individually.
- [JUnit Result Summarizer](projects/junit-summary/) — Parses JUnit-style XML into passed, failed, errored and skipped case totals with failure names.
- [Semantic Version Precedence Sorter](projects/semver-sort/) — Sorts release identifiers by semantic version precedence, including mixed numeric and text prerelease identifiers.
- [Static Asset Manifest Comparator](projects/asset-manifest/) — Produces a content-based change set for text assets across two release manifests.

## Manufacturing and logistics

- [Bill of Materials Explosion](projects/bill-of-materials/) — Expands multilevel assembly quantities and combines repeated leaf components across branches.
- [Dock Turnaround Breakdown](projects/dock-turnaround/) — Separates yard waiting time from loading time and ranks docks by average turnaround.
- [Equipment Service Queue](projects/maintenance-due/) — Builds a maintenance queue from current operating hours and the latest recorded service reading.
- [First Pass Yield Tracker](projects/factory-yield/) — Calculates first-pass yield from the initial inspection of each unit at each work center.
- [Reset-Aware Meter Consumption](projects/meter-deltas/) — Derives interval consumption from cumulative meter readings and flags counter resets.
- [Room Capacity Conflict Monitor](projects/room-conflicts/) — Sweeps reservation start and end events to find intervals where simultaneous attendance exceeds room capacity.
- [Stockout Episode Tracker](projects/stockout-spells/) — Identifies consecutive zero-stock observations and reports the start and length of each daily stockout.
- [Transit Headway Monitor](projects/transit-headways/) — Compares observed departure spacing with a route target and identifies bunched or delayed services.
- [Warehouse Transfer Balancer](projects/warehouse-transfers/) — Balances inter-warehouse transfers and reports net quantity changes by site and SKU.
- [Work Order Stage Dwell](projects/work-order-dwell/) — Totals time spent in each production stage using successive work-order transitions.

## Media, geometry and model evaluation

- [Audio Waveform Envelope](projects/waveform-envelope/) — Reduces sample data to per-window minimum, maximum and RMS amplitudes for waveform previews.
- [Caption Timing Auditor](projects/caption-timing/) — Checks subtitle cue durations, overlaps and reading speed against a configurable threshold.
- [Classifier Error Breakdown](projects/confusion-report/) — Computes one-vs-rest precision, recall and support per label from multiclass predictions.
- [Grayscale Histogram Equalizer](projects/image-histogram/) — Remaps grayscale pixels using a cumulative histogram to expand tonal range.
- [Map Polyline Simplifier](projects/polyline-reducer/) — Simplifies two-dimensional polylines by retaining vertices whose deviation from the endpoint segment exceeds tolerance.
- [Rolling-Origin Forecast Evaluator](projects/forecast-backtest/) — Evaluates a moving-average forecast using only preceding observations at each prediction step.
- [Silence Interval Detector](projects/silence-runs/) — Extracts contiguous quiet sample runs meeting a minimum duration and amplitude threshold.
- [Sprite Atlas Shelf Packer](projects/sprite-packing/) — Places ordered sprite rectangles on shelves within a fixed atlas width and reports coordinates and used height.
- [Video Edit Decision Timeline](projects/edit-timeline/) — Converts source clip ranges into a continuous frame timeline and formats non-drop-frame timecodes.

## Operations and customer analytics

- [Course Prerequisite Checker](projects/course-readiness/) — Finds courses a learner has yet to complete for which all direct prerequisites are satisfied.
- [Editorial Schedule Adherence](projects/content-cadence/) — Classifies planned releases by comparing scheduled dates with earliest publication records.
- [Feature Adoption Breadth](projects/feature-adoption/) — Counts distinct adopted features per active account and measures coverage of the released feature catalog.
- [Library Hold Queue](projects/library-holds/) — Assigns available copies of a title to waiting readers in request order.
- [Paired Assessment Gains](projects/assessment-gains/) — Pairs pre- and post-assessment scores within each learner and reports changes for complete pairs.
- [Search Coverage Audit](projects/search-zero-results/) — Ranks normalized search phrases by zero-result frequency and reports the number of affected sessions.
- [Support First Reply Timer](projects/support-first-reply/) — Measures elapsed time from ticket opening to the first agent reply and counts tickets awaiting a response.
- [Team Skill Coverage Matrix](projects/skills-coverage/) — Compares required skill coverage with a roster of qualified team members and reports staffing gaps.
- [Ticket Reopen Counter](projects/ticket-reopens/) — Counts actual closed-to-open transitions while ignoring repeated status snapshots.
- [Video Completion Distribution](projects/video-completion/) — Classifies playback sessions by the fraction of video duration reached and counts completions.

## Reliability and infrastructure

- [Build Retry Outcome Analyzer](projects/build-flakiness/) — Identifies test cases that failed and passed within the same build across retries.
- [Deployment Outcome Metrics](projects/deployment-outcomes/) — Computes deployment counts, failure rates and average successful deployment durations per service.
- [Endpoint Latency Percentiles](projects/latency-percentile/) — Calculates nearest-rank p95 and p50 request latency by endpoint using SQL window functions.
- [Incident Overlap Finder](projects/incident-overlap/) — Finds incidents affecting the same service simultaneously and calculates overlap duration.
- [Log Template Burst Comparison](projects/log-template-counts/) — Compares per-template event counts across two observation windows and ranks increases.
- [Pipeline Freshness Audit](projects/pipeline-freshness/) — Compares the latest successful pipeline run against a per-dataset freshness target.
- [Queue Backlog Timeline](projects/queue-backlog/) — Reconstructs queue depth and peak backlog from timestamped arrivals and departures.
- [Service Ownership Coverage](projects/service-coverage/) — Audits active service ownership and highlights missing or ambiguous primary assignments.
- [Storage Growth Tracker](projects/disk-growth/) — Computes changes in used storage and average daily growth between volume snapshots.
- [Telemetry Gap Detector](projects/telemetry-gaps/) — Locates missing sampling intervals by comparing consecutive device timestamps with the configured cadence.

## Starter projects

- [Build Dependency Scheduler](projects/build-scheduler/) — Computes earliest completion times and the critical path across parallel build tasks, with checks for cycles and missing dependencies.
- [Event Session Analytics](projects/event-sessions/) — Groups unordered events into user sessions with SQLite window functions and reports duration boundaries and event counts.
- [Inventory Reorder Planner](projects/stock-reorder/) — Calculates reorder quantities from demand, supplier lead time, reservations and inbound stock, rounding purchases to full case packs.
- [Return Reason Report](projects/returns-report/) — Groups return records by reason and reports counts, total refund amounts and average refunds.
- [Service Error Budget Analyzer](projects/service-budget/) — Aggregates request windows by service and calculates error-budget burn against a configurable availability target.
