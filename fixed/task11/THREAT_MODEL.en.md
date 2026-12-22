# Threat Model — “E-Journal” (Task 11)

<!--
How to complete it (details: the exercise README.en.md):
  * Work in fixed/task11/THREAT_MODEL.md. Replace every TODO marker with content.
  * The automated test checks structure: a DFD with a trust boundary (subgraph), coverage of
    S, T, R, I, D, E, a minimum number of threats, and no TODO markers. The instructor evaluates quality.
  * Use LATIN letters in the STRIDE column (S, T, R, I, D, E)—several may be used, e.g., "T, E".
  * Do not delete the STRIDE-TABLE:core and STRIDE-TABLE:ai comments; the test uses them to find the tables.
-->

**Author(s):** TODO
**Date:** TODO
**Code version (commit):** TODO

## 1. What are we building? — scope, assets, assumptions

TODO: 3–6 sentences—system purpose, users and roles, which data is valuable (assets) and why,
and what assumptions you make (e.g., “the API is accessible only over HTTPS”).

## 2. Data Flow Diagram (DFD)

Complete the diagram: data stores, all flows, and **trust boundaries** (`subgraph`).

```mermaid
flowchart LR
    student([Student]) -- "login, profile, homework" --> api[[Flask API: E-Journal]]
    teacher([Instructor]) -- "TODO" --> api
    %% TODO: data stores, e.g., db[(Users and grades)], audit[(Audit log)]
    %% TODO: trust boundaries, e.g., subgraph srv["Boundary: server"] ... end
```

## 3. What could go wrong? — STRIDE table

At least **8 threats**, with at least one for each letter **S, T, R, I, D, E**. Status: `fixed`, `risk accepted`,
or `deferred` + how it was verified (test, code review, tool). The first row is an example.

<!-- STRIDE-TABLE:core -->
| ID  | STRIDE | DFD element | Threat (what could go wrong) | Countermeasure | Status / verification |
|-----|--------|-------------|------------------------------|----------------|-----------------------|
| C01 | S | Flow “login” → API (`POST /api/login`) | Password guessing (brute force, credential stuffing) | Rate limiting, temporary lockout, MFA/passkeys for instructors | deferred — outside code scope; recorded in backlog |
| C02 | TODO | TODO | TODO | TODO | TODO |
| C03 | TODO | TODO | TODO | TODO | TODO |
| C04 | TODO | TODO | TODO | TODO | TODO |
| C05 | TODO | TODO | TODO | TODO | TODO |
| C06 | TODO | TODO | TODO | TODO | TODO |
| C07 | TODO | TODO | TODO | TODO | TODO |
| C08 | TODO | TODO | TODO | TODO | TODO |

## 4. Extension: AI assistant with MCP tools (Part C of the README)

Add the new elements (agent, LLM provider, MCP servers, skills)—in a new diagram or the one above.

```mermaid
flowchart LR
    %% TODO: agent, LLM provider, MCP servers (gradebook-mcp, mail-mcp), skills, trust boundaries
```

At least **4 threats** covering at least **4 different STRIDE letters**.

<!-- STRIDE-TABLE:ai -->
| ID  | STRIDE | DFD element | Threat (what could go wrong) | Countermeasure | Status / verification |
|-----|--------|-------------|------------------------------|----------------|-----------------------|
| A01 | TODO | TODO | TODO | TODO | TODO |
| A02 | TODO | TODO | TODO | TODO | TODO |
| A03 | TODO | TODO | TODO | TODO | TODO |
| A04 | TODO | TODO | TODO | TODO | TODO |

## 5. Did we do a good job? — verification and residual risk

TODO: which tests/tools confirm the countermeasures; which risks you accept and why;
when (after what changes) you will review the model.
