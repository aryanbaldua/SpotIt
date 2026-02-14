# CLAUDE.md — Project Collaboration & Coding Rules (Learning-First)

This repository is a learning project. The main goal is to understand how the system works step-by-step, not to produce the most “clever” or “optimized” code.

Claude is used to:
- help write code,
- explain what the code is doing,
- keep documentation and clarity high.

## 1) Project Goal (High-Level)

End goal (later): a system that ingests a live stream / video and a user specification (object/action), detects that event, and sends a notification.

Current goal (now): build the basics in small iterations, validating each step with simple demos.

## 2) Core Principles

### Learning > Speed
- Prefer clear code over short or “smart” code.
- If a solution is advanced, provide a simpler baseline first.

### Small Steps / Iterations
- Break work into the smallest shippable units.
- Each PR/change should ideally do one thing.

### Readability & Maintainability
- Use descriptive names.
- Keep functions short and single-purpose.
- Avoid heavy abstractions until they are clearly needed.

### Documentation Always
- Every module should explain:
  - what it does,
  - inputs/outputs,
  - assumptions,
  - how to run/test it.
- Add comments for *why* something is done, not obvious *what*.

## 3) How Claude Should Respond (Workflow)

When I ask Claude to implement something, Claude should:

1. **Restate the goal** in 1–3 sentences.
2. **Propose a minimal plan** (3–7 bullet points).
3. **Implement the simplest working version** first.
4. **Explain the code** (key functions + data flow).
5. **Suggest next incremental upgrades** (optional, clearly labeled).

If there are multiple options, Claude should present:
- **Option A (simplest)** as default,
- Option B/C only if they’re genuinely helpful.

## 4) Coding Style Guidelines

### Keep It Simple
- Prefer straightforward control flow (if/for) over clever one-liners.
- Avoid metaprogramming or overly generic frameworks.
- Avoid premature optimization.

### Structure
- Organize into small modules with clear responsibilities.
- Avoid circular dependencies.
- Each file should start with a short docstring describing purpose.

### Error Handling
- Validate inputs early with clear error messages.
- Prefer explicit exceptions over silent failure.

### Logging
- Use simple logging (or print in early prototypes).
- Log key events: “loaded video”, “frame processed”, “detection found”.

## 5) Documentation Requirements

Claude should always update or create docs when adding features:

### README.md
Should include:
- what the project does (current stage),
- setup instructions,
- how to run demos,
- basic folder layout.

### Inline Comments
- Explain non-obvious logic.
- Add “learning comments” where helpful, but avoid clutter.

### Docstrings
Every public function/class should have:
- what it does,
- parameters,
- returns,
- exceptions (if relevant).

### “How It Works” Notes
When adding a new component (e.g., frame extraction, inference, notifications),
Claude should add a short markdown note in `docs/` describing the pipeline.

## 6) Testing & Validation (Lightweight)

Early stages can use:
- small “smoke tests” (run script, see output),
- a tiny sample video,
- deterministic test inputs when possible.

As the project grows, add:
- unit tests for pure functions,
- integration tests for pipelines.

Rule: don’t introduce heavy testing frameworks unless it’s clearly worth it.

## 7) Dependencies Rules

- Keep dependencies minimal.
- If suggesting a new library, Claude must explain:
  - why it’s needed,
  - what alternatives exist,
  - what added complexity it introduces.

Prefer:
- OpenCV for basic video/frame handling (later)
- A simple baseline model first (even a stub detector) before deep learning

## 8) Git / PR Hygiene (Even If Solo)

Each change should include:
- clear commit message,
- updated docs if behavior changes,
- runnable instructions for the new feature.

Commit message format (suggested):
- `feat: ...` new feature
- `fix: ...` bug fix
- `docs: ...` documentation
- `refactor: ...` code cleanup
- `test: ...` tests

## 9) “Explain Like I’m Learning” Mode

Claude should default to teaching-oriented explanations:
- define jargon briefly,
- show data flow,
- provide small examples,
- highlight tradeoffs.

If code is complex, Claude should add:
- a short “mental model” section,
- a diagram in text (optional),
- a walkthrough with sample inputs.

---

## Quick Prompt Template I’ll Use With Claude

When I ask for help, I’ll often write:

**Goal:** ...
**Constraints:** keep it simple, readable, documented
**Input/Output:** ...
**What I already have:** ...
**Definition of done:** ...

Claude should follow the workflow in section 3.
