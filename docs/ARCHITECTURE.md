# Architecture

## Principles
Core skills are executable instructions, not an autonomous multi-agent engine. Keep instructions short, load references on demand, choose optional tools according to the task. Separate artistic judgment from deterministic checks. Project-local DESIGN.md is the source of truth for a given product. No central service or secret is required.

```mermaid
flowchart TD
 U[User brief / existing project] --> O[Core routing skill]
 O --> A[Art direction]
 O --> S[Design system]
 O --> C[Composition]
 O --> M[Motion]
 O --> R[Review and redesign]
 A --> D[DESIGN.md + tokens]
 S --> D
 D --> C
 C --> P[Local preview]
 M --> P
 P --> R
 R --> E[Evidence + human acceptance]
 R -->|Fix| C
 O --> X[Portable SKILL]
 X --> W[WorkBuddy expert / skill packaging]
```

## Differentiation
Task-specific creative direction, real product proof, Chinese typography, preserving existing functionality, explicit evidence gates and platform-independent skills. Use optional ecosystem references without copying their source. No claim that automated checks measure aesthetic quality.

## Roadmap
- v0.1: original portable skills, static example, browser checks and market packaging.
- v0.2: more original examples (dashboard, editorial, creative workstation), accessible token contrast checker, benchmark briefs and baseline comparisons.
- v0.3: multi-page audit, axe-core integration, visual regression with tolerances, framework adapters and template CLI.
- v0.4: WorkBuddy expert team with explicit handoff contracts; evaluate whether parallel roles outperform the single expert.
- v1.0: reproducible cross-Agent evaluation, stable configuration schema, tested packages and contributor governance.

## Benchmark plan
Use the same brief, model, stack and budget with/without the skill. Track actual task success, layout checks, keyboard tests, review rubric from blinded human reviewers, time and token cost. Record model/version and prompts; never invent uplift. Add three initial briefs: a tech landing, an AI quota dashboard, and a redesign preserving workflows. See benchmarks/briefs.md.
