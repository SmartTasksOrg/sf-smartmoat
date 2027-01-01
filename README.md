# sf-smartmoat — score the work AI can't easily take — and widen your moat

**See which of your role's tasks are most exposed to automation, and what to do about it.**

```
pip install sf-smartmoat        # one command · imports out of the box
```

Keywords: AI job exposure · automation risk · future of work · skills moat · task exposure score · AI-proof skills · workforce planning.

🏛 **Maps to:** NIST AI RMF MAP · EU AI Act Art.9 · Colorado AI Act impact assessment · NYC Local Law 144 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartmoat** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartmoat([sf-smartmoat]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartmoat
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- You don't know **which of your tasks are most exposed** to AI automation.
- Leadership is asking **'what's our moat?'** and you have no number.
- Reskilling is **guesswork** — no ranking of what to double down on.
- You want an **auditable exposure score per role**, not vibes.

## 👥 Who this is for

Individuals planning their skills, managers planning teams, and leaders doing workforce strategy.

## ⚠️  The problem

'Will AI take my job?' is the wrong question. 'Which of my tasks is it already good at, and which is my durable moat?' is answerable — if you score it.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| high-exposure task, no plan | automation risk | ✕ blindsided |
| no moat measurement | strategy | ✕ vibes |
| reskilling misaimed | workforce planning | ✕ wasted |

## ✅  The solution

```python
from sf_smartmoat.core import score, plan
s = score("paralegal")          # MoatScore(exposure, moat, percentile)
moves = plan(s)                 # concrete moves to widen the moat
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| a role name | `score(role)` → MoatScore |
| your own task list | `Task(name, agent_exposure, human_moat)` + profiles |
| a plan | `plan(score)` → prioritized moves |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ score() returns MoatScore(exposure, moat, percentile)
 ✓ symptom tests pass — real score()/plan() on a role
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| simulate the collapse | **sf-smartsim** |
| standardize the response | **sf-smartstandard** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
