---
title: "Stamp"
filetype: "documentation"
type: "specification"
domain: "methodology"
version: "0.1.0"
doi: "10.5281/zenodo.18436622"
status: "Active"
created: "2026-01-16"
updated: "2026-01-31"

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
ai_assistance_details: "AI-assisted drafting and structural refinement under direct human authorship, review, and final approval."

dependencies: []

anchors: []
---

<p align="center">
  <img src="https://raw.githubusercontent.com/Waveframe-Labs/.github/main/assets/branding/canon_wf_logo_extended.png" width="700">
</p> 

# Stamp

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.18436622">
    <img src="https://zenodo.org/badge/DOI/10.5281/zenodo.18436622.svg" />
  </a>
  <a href="https://waveframelabs.org">
    <img src="https://img.shields.io/badge/WAVEFRAME%20LABS-Institutional%20Repository-FF6A00?style=flat" />
  </a>
  <img src="https://img.shields.io/badge/version-0.1.2-blue?style=flat" />
  <a href="https://orcid.org/0009-0006-6043-9295">
    <img src="https://img.shields.io/badge/ORCID-0009--0006--6043--9295-A6CE39?logo=orcid&logoColor=white&style=flat" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-Apache--2.0-lightgrey?style=flat" />
  </a>
</p>

**Stamp** is a deterministic metadata validation and remediation tool for governed research artifacts.

It validates artifact metadata against a formal schema, emits **structured diagnostics**, proposes **safe mechanical fixes**, and produces **human-action remediation summaries** when automation ends.

Stamp is designed to be:

* schema-agnostic
* policy-neutral
* reproducible
* machine- and human-readable

It is a **front door** to governed research workflows — not an enforcement engine.

Stamp does not embed or assume any specific governance policy. All schemas are supplied explicitly at runtime.

---

## Getting Started

If you’re new to Stamp and want to understand **how to install it, run it, and interpret its output**, start here:

**[Getting Started with Waveframe-Stamp](GETTING_STARTED.md)**

This guide walks through installation, common workflows, and understanding the JSON output. It is written for users with **no prior knowledge** of Waveframe Labs or ARI.

### Installation

**Standard Install (Recommended)**
```bash
pip install waveframe-stamp
```

**Local Development**

```bash
git clone [https://github.com/Waveframe-Labs/Waveframe-Stamp.git](https://github.com/Waveframe-Labs/Waveframe-Stamp.git)
cd Waveframe-Stamp
pip install -e .
```

### Quick Usage

Stamp commands emit **explicit JSON** to stdout for deterministic tooling and automation.

**Validate a single artifact:**

```bash
stamp validate run artifact.md --schema ari-metadata.schema.v3.0.2.json
```

**Validate an entire repository (or directory):**

```bash
stamp validate repo . --schema ari-metadata.schema.v3.0.2.json
```

*Note: Only artifacts that explicitly declare metadata are governed and validated. Execution traces generated via `--trace-out` are immutable and excluded from validation.*

---

## Shell Compatibility

Stamp is shell-agnostic. All CLI commands emit explicit JSON and do not rely on shell-specific behavior.

* **Linux / macOS:** Pipe output to tools like `jq` if desired.
* **Windows (PowerShell):** Use `ConvertFrom-Json | ConvertTo-Json -Depth 10`.
* **CI systems:** Consume raw JSON directly.

No external shell tooling is required to run Stamp itself.

---

## What Stamp Is (and Is Not)

### Stamp **is**

* A metadata extractor
* A schema validator
* A diagnostic normalizer (Canonical Diagnostic Objects / CDOs)
* A safe auto-fix engine (conservative by design)
* A human-action explainer (remediation summaries)

### Stamp **is not**

* A policy engine
* A governance authority
* A content validator
* An opinionated formatter
* An enforcement mechanism (that’s CRI-CORE)

Stamp explains **what is wrong**, **what can be fixed automatically**, and **what requires human judgment** — nothing more, nothing less.

---

## High-Level Architecture

```
Artifact
  ↓
[ Extraction ]
  ↓
[ Schema Resolution ]
  ↓
[ Validation ]
  ↓
[ Diagnostics (CDOs) ]
  ↓
┌───────────────┬───────────────────┐
│ Auto Fix      │ Human Remediation │
│ (safe only)   │ Summary           │
└───────────────┴───────────────────┘
```

Each layer is deterministic and independently testable.

---

## Design Principles

* **Determinism over convenience**
* **Traceability over magic**
* **No self-approval**
* **Separation of validation, fixing, and judgment**
* **Format-agnostic governance**

Stamp should always be boring, predictable, and explainable.

---

## Status

> Architecture stable
> Core contracts frozen
> UX and packaging hardening in progress

---  

## Governance Semantics

Stamp distinguishes between **discovered artifacts** and **governed artifacts**.

An artifact is considered *governed* if and only if it explicitly declares a metadata block
(YAML frontmatter or HTML-comment metadata).

During repository validation:

- files without metadata are discovered
- but are intentionally ignored
- and are not treated as failures

This is a deliberate governance boundary.

Stamp never guesses intent and never infers governance.

---

## Execution Traces

Stamp can emit an immutable execution trace artifact using:

```bash
--trace-out traces/stamp-validation-trace.json
```  
Trace artifacts record:

- tool identity and version
- command executed
- schema used
- timestamps
- per-artifact validation results

Execution traces are:

- machine-validated
- immutable audit records
- intentionally excluded from metadata governance

They exist to support auditability and downstream enforcement tooling.

---  

## License

Stamp is released under the **Apache License, Version 2.0.**  

See the LICENSE file for the full text.

---

## Citation

If you use Stamp in academic work, tooling research, or technical documentation, please cite it as follows.

BibTeX
```  
@software{stamp_2026,
  title        = {Stamp: A Schema-Agnostic Structural Diagnostics Engine},
  author       = {Wright, Shawn C.},
  orcid        = {0009-0006-6043-9295},
  year         = {2026},
  version      = {0.1.2},
  publisher    = {Waveframe Labs},
  url          = {https://github.com/Waveframe-Labs/Waveframe-Stamp},
  doi          = {10.5281/zenodo.18436622}
}  
```  

---  

<div align="center">
<sub>© 2026 Waveframe Labs</sub>
</div>

## Validation scope and limits

Stamp supports YAML front matter at the start of Markdown files and HTML-comment metadata at the start of a file, including docstring-wrapped HTML comments. Schemas are JSON Schema Draft 2020-12. Repository mode checks only files that declare metadata; files without a metadata block are skipped, while malformed, empty, or declared-null metadata fails. A repository scan that checks zero governed files reports a warning because that pass establishes nothing.

Malformed metadata is reported before schema evaluation, including with a permissive schema. YAML dates and timestamps must be quoted when they are intended as strings; unquoted values parse as non-JSON date/time values and produce a diagnostic rather than a traceback or silent coercion.

If a schema contains no recognized validation assertions, Stamp emits a `schema.no_assertions` warning. Use `--strict-schema` to make that condition fail. This guards against supplying a JSON catalog or other non-schema file by mistake. A Stamp pass establishes only that the extracted metadata satisfies the supplied schema. It does not establish that the document body is correct, reproducible, complete, or conformant to any external standard unless the supplied schema actually encodes those checks.
