---
title: "Stamp — Changelog"
filetype: "log"
type: "normative"
domain: "documentation"
version: "0.1.1"
doi: "10.5281/zenodo.18453155"
status: "Active"
created: "2026-01-18"
updated: "2026-02-01"

author:
  name: "Shawn C. Wright"
  email: "swright@waveframelabs.org"
  orcid: "https://orcid.org/0009-0006-6043-9295"

maintainer:
  name: "Waveframe Labs"
  url: "https://waveframelabs.org"

license: "Apache-2.0"

copyright:
  holder: "Waveframe Labs"
  year: "2026"

ai_assisted: "partial"
ai_assistance_details: "AI-assisted drafting and wording of changelog entries and release documentation under direct human authorship, review, and final approval."


dependencies: []

anchors:
  - STAMP-CHANGELOG-v0.1.1
---

# Stamp — Change Log

This document records **material design decisions, contract freezes, and layer-level milestones** for the Stamp project.

It is **not a release log** and does **not imply end-user readiness**.

Its purpose is to provide an auditable history of how the Stamp layer reached its current form, such that downstream systems (notably **CRI-CORE**) may rely on its guarantees without re-interpreting intent.

---  

## [v0.1.2] — Validation Honesty Fixes

- Malformed single-file metadata now fails before schema evaluation.
- Unquoted YAML dates/timestamps produce diagnostics instead of tracebacks or silent coercion.
- Schemas with no recognized assertions warn, and fail with `--strict-schema`.
- Zero-governed-file repository scans warn that the pass establishes nothing.
- Validation scope and limits documented.

## [v0.1.1] — Fixture Provenance Normalization & DOI Attribution

### Added

- Concept DOI and version DOI references were added to governed documentation and metadata fields where applicable.
- DOI badge and citation references were introduced in README artifacts.
- v0.1.1 Zenodo DOI to governed documentation (CHANGELOG, GETTING_STARTED)

### Changed

#### Fixture contracts

- Revised Canonical Diagnostic Object (CDO) fixtures to:
  - use fixture-only provenance values
  - remove coupling to real tool versions and validator engines
  - normalize diagnostic identifiers to the frozen CDO vocabulary
- Revised Normalization Proposal Object (NPO) fixtures to:
  - align diagnostic identifiers with the CDO fixture vocabulary
  - use fixture-only provenance (`fixture`, `fixture-v1`, `fixture-mock`)
  - remove implicit references to real Stamp executions or schema engines

These changes ensure that fixture files represent
**contract-level expectations only**, not historical tool behavior.

#### Metadata attribution

- Populated Concept DOI and version DOI fields where applicable.
- Updated citation and badge references to reflect Zenodo records.
- Corrected AI assistance declarations in documentation metadata where previously marked as none.

### Rationale

This release removes epistemic leakage between contract fixtures and
runtime execution, and establishes authoritative DOI attribution for
the Stamp layer without modifying core validation or normalization logic.

---  

## [v0.1.1] — Packaging Hotfix

### Fixed
- Added missing runtime dependency on **PyYAML** to prevent `ModuleNotFoundError: No module named 'yaml'` when invoking the Stamp CLI on clean environments.

---  

## [v0.1.0] — Stamp Core Layer

> Core architecture complete. Contracts stabilizing. UX hardening in progress.

### Added

#### Core Validation & Diagnostics

- Canonical Diagnostic Object (CDO) v1 schema
- Deterministic normalization of all `jsonschema` errors into CDOs
- Stable diagnostic IDs suitable for ABI-level reliance
- Full preservation of:
  - schema keyword
  - instance path
  - schema path
  - semantic error meaning

#### Fix & Remediation Model

- Normalization Proposal Object (NPO) v1 schema
- Deterministic diagnostic → proposal mapping
- Explicit separation between:
  - **fact emission** (validation)
  - **claim emission** (fix proposals)
  - **judgment** (human remediation)

#### CLI & Execution Semantics

- `validate run` — single-artifact validation
- `validate repo` — governed-repository validation
- Governance gate: only artifacts that **explicitly declare metadata** are validated
- Structured JSON output for:
  - diagnostics
  - summaries
  - fix proposals
  - remediation summaries
- Pipeable, deterministic CLI output suitable for tooling (`jq`, PowerShell, CI)

#### Execution Trace Artifacts

- Deterministic execution trace artifact format (`ExecutionTrace`)
- Machine-validated trace schema
- Trace artifacts treated as **immutable execution evidence**
- Explicit exclusion of trace artifacts from metadata governance
- Support for committing traces under `traces/` as audit records

#### Discovery & Extraction

- Deterministic artifact discovery with exclusion rules
- Explicit metadata extraction precedence:
  1. Markdown YAML frontmatter
  2. HTML-comment metadata
  3. Ungoverned (ignored)
- No heuristic guessing or fallback inference

---

### Frozen (Normative Contracts)

The following behaviors are now **contractually frozen** for Stamp v1:

#### Diagnostic Contract (CDO)

- Diagnostics represent **facts only**
- No inferred intent
- No policy interpretation
- No mutation logic

#### Fix Proposal Contract (NPO)

- Proposals represent **claims**, not actions
- Proposal IDs are deterministic and hash-derived
- Flat proposal lists (no ordering, no execution semantics)

#### Governance Boundaries

- Validation, fixing, and enforcement are strictly decoupled
- Stamp never:
  - applies fixes implicitly
  - approves changes
  - enforces policy
  - mutates artifacts without explicit user command

These guarantees are relied upon by downstream enforcement layers.

---

### Explicit Non-Goals (Reaffirmed)

Stamp **will not**:

- Validate artifact *content*
- Interpret policy or governance intent
- Enforce compliance decisions
- Manage approvals, workflows, or signatures
- Integrate enforcement logic (delegated to CRI-CORE)

Stamp stops **exactly** where human or institutional judgment begins.

---  

### Added — Formal Test Structure

- Introduced a standard `tests/` directory to establish the canonical location for future unit and integration tests.
- Clarified the architectural distinction between:
  - `tests/` — formal, automated unit/integration tests (pytest-compatible)
  - `scripts/` — developer-facing execution and smoke-test utilities
  - `fixtures/` — stable, versioned test fixtures
  - `examples/` — user-facing demonstration artifacts
- Added documentation explicitly stating that the presence of `tests/` reflects **structural readiness**, not implied test coverage.

This change aligns the repository with conventional Python tooling expectations while preserving Stamp’s explicit separation between validation logic, execution scripts, and test artifacts.

--- 

## [2026-01-30] — Metadata Compliance Repair

### Fixed

- Repaired seven governed artifacts that failed ARI metadata schema validation
- Resolved structural and conditional metadata violations identified by Stamp diagnostics
- Restored full repository-level validation pass under:
  - governed-only semantics
  - deterministic extraction rules
  - ARI metadata schema v3.0.2

### Notes

This change is corrective only.

No validation, diagnostic, fixing, or governance logic was modified.
Only artifact metadata content was revised to conform to the declared schema. 

### Documentation

- Restored and formalized README sections for:
  - governed-only validation semantics
  - execution trace artifacts and their non-governed status
  - licensing information
  - citation and BibTeX reference

### Packaging metadata

- Added PyPI `classifiers` to improve ecosystem compatibility and indexing.
- Added `keywords` to improve discoverability on PyPI.

---  

## [2026-01-29] — Repository Structure Normalization

### Changed

- Renamed `runner/` → `scripts/` to align with standard Python repository conventions for standalone execution and developer utilities.
- Renamed `testdata/` → `examples/` to clarify intent as **user-facing demonstration artifacts** rather than internal test fixtures.
- Updated corresponding folder READMEs to reflect naming changes and clarify scope, usage, and non-test status.

### Removed

- Deleted legacy `archive/` directory.
  - Historical or deprecated materials are now expected to be recovered via version control history rather than retained in-tree.
  - Removal eliminates ambiguity about active vs inactive artifacts and aligns with Stamp’s determinism and clarity principles.

### Rationale

These changes improve external readability, reduce ambiguity for collaborators and reviewers, and align the repository layout with widely recognized Python and open-source conventions—without altering any core contracts or execution semantics.

---  

## [2026-01-29] — Repository Documentation Completion

### Added

#### Root-Level Documentation

- Finalized **README.md** as the authoritative entry point for the repository
- Added **Getting Started** section with:
  - Installation paths (editable install and packaged usage)
  - Minimal, copy-safe CLI examples
  - Explicit shell compatibility guidance
- Linked **GETTING_STARTED.md** as the primary onboarding document
- Added **RELEASING.md** to document release, tagging, and publication procedures
- Added **CITATION.cff** to support citation indexing and academic reuse

#### Directory-Level READMEs

Added dedicated README files to all major repository subdirectories to eliminate ambiguity and support external review:

- `docs/` — operational and conceptual documentation
- `figures/` — visual assets and usage constraints
- `fixtures/` — versioned normative test fixtures
- `runner/` — fixture execution and smoke test runners
- `schemas/` — frozen schema contracts (CDO v1, NPO v1)
- `testdata/` — non-normative sandbox artifacts
- `traces/` — immutable execution evidence

Each directory README:
- Declares scope and intent
- Distinguishes normative vs non-normative content
- Explicitly documents governance and immutability expectations

### Outcome

The repository is now **self-describing at every level**, enabling:
- Zero-context external review
- Deterministic onboarding
- Clear separation between core logic, documentation, fixtures, and execution evidence

This documentation pass does not alter any runtime behavior or contracts.

---  

## [2026-01-29] — Packaging, CLI Identity, and Documentation Hardening

### Added

- Formalized Python packaging via `pyproject.toml`
  - Declared canonical project metadata
  - Defined console script entrypoint (`stamp`)
  - Enabled `pip install -e .` and PATH-based CLI usage
- Established **JSON-first CLI output contract**
  - All structured CLI output (diagnostics, summaries, remediation, proposals) now emits explicit JSON
  - Output is deterministic, pipeable, and shell-agnostic
- Added execution trace governance semantics
  - Trace artifacts defined as immutable execution evidence
  - Explicit exclusion of trace artifacts from metadata governance
  - Standardized trace storage under `traces/`

### Changed

- Renamed project identity to **`waveframe-stamp`** to avoid namespace collision with an existing PyPI package
- Standardized tool identity and version reporting across:
  - CLI output
  - Execution traces
  - Internal constants
- Updated README to serve as the **authoritative entry point** for:
  - Purpose and scope
  - Governance boundaries
  - CLI usage
  - Shell compatibility
  - Installation and quick start guidance

### Clarified

- Distinguished between:
  - **Repository cloning** vs **package installation**
  - **Validation tooling** vs **enforcement layers**
- Documented shell compatibility explicitly:
  - Bash / zsh (`jq`)
  - PowerShell (`ConvertFrom-Json`)
  - CI and automation environments
- Confirmed that Stamp is a **front-door validation layer**, not a policy authority or enforcement engine

### Deferred

- Public PyPI publication (pending final naming, license confirmation, and release tagging)
- DOI finalization (to be updated post-release)
- Formal release tagging (blocked on documentation and integration readiness)

This entry reflects a transition from internal prototyping to a
**stable, externally-consumable CLI tool with frozen core contracts**.

---

## [2026-01-29] — Core Architecture Lock-In

### Milestones

- Completed end-to-end repository validation with governed-only semantics
- Confirmed deterministic behavior across:
  - discovery
  - extraction
  - validation
  - diagnostics
  - trace generation
- Standardized tool identity and version reporting
- Normalized all CLI structured output to JSON
- Finalized README as authoritative architectural explanation

### Outcome

Stamp is now a **stable, boring, explainable front door** to governed research workflows.

---

## [2026-01-18] — Architecture & Contract Finalization (Initial)

- Completed stress-testing of mechanical, inferred, ambiguous, and prohibited normalization scenarios
- Formalized epistemic classifications for normalization proposals
- Locked governance boundary between:
  - Facts (CDO)
  - Claims (NPO)
- Declared readiness to serve as an upstream dependency for CRI-CORE

---

## Status

- **Layer completeness:** Achieved
- **Core contracts:** Frozen (v1)
- **Execution semantics:** Stable
- **Trace artifacts:** Enabled
- **Documentation:** Complete
- **Release tag:** Pending (post-integration)

Stamp is no longer exploratory. Remaining work is polish, UX, and integration.

---

<div align="center">
  <sub>© 2026 Waveframe Labs — Governed under the Aurora Research Initiative (ARI)</sub>
</div>
