"""
<!--
title: "Stamp — Metadata Validation and Diagnostic Emission Module"
filetype: "operational"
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
ai_assistance_details: "AI-assisted drafting of validation flow and diagnostic translation integration, with human-defined semantics, review, and final control."
dependencies: []
anchors: []
-->
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

from jsonschema import Draft202012Validator

from stamp.cdo import translate_validation_errors_to_cdos  # type: ignore
from stamp.extract import ExtractedMetadata
from stamp.schema import ResolvedSchema


@dataclass(frozen=True)
class ValidationResult:
    artifact_path: Optional[Path]
    schema_id: str
    diagnostics: List[Dict[str, Any]]


def _validate_instance(instance: Any, schema: Dict[str, Any]) -> List[Any]:
    """
    Run Draft 2020-12 validation and collect ALL errors.
    Returns raw jsonschema error objects.
    """
    validator = Draft202012Validator(schema)
    return list(validator.iter_errors(instance))


_ASSERTION_KEYWORDS = {
    "type", "enum", "const", "properties", "required",
    "additionalProperties", "items", "contains", "allOf", "anyOf",
    "oneOf", "not", "if", "pattern", "format", "minimum", "maximum",
    "exclusiveMinimum", "exclusiveMaximum", "minLength", "maxLength",
    "minItems", "maxItems", "uniqueItems", "minProperties",
    "maxProperties", "propertyNames", "dependentRequired",
    "dependentSchemas", "prefixItems", "unevaluatedProperties",
    "unevaluatedItems", "$ref", "$dynamicRef",
}


def _schema_has_assertions(node: Any) -> bool:
    if isinstance(node, dict):
        if _ASSERTION_KEYWORDS.intersection(node):
            return True
        return any(_schema_has_assertions(v) for v in node.values())
    if isinstance(node, list):
        return any(_schema_has_assertions(v) for v in node)
    return False


def _non_json_diagnostics(instance: Any, path: str = "") -> List[Dict[str, Any]]:
    diagnostics: List[Dict[str, Any]] = []
    if isinstance(instance, dict):
        for key, value in instance.items():
            diagnostics.extend(_non_json_diagnostics(value, f"{path}/{key}"))
    elif isinstance(instance, list):
        for i, value in enumerate(instance):
            diagnostics.extend(_non_json_diagnostics(value, f"{path}/{i}"))
    elif instance is not None and not isinstance(instance, (str, int, float, bool)):
        diagnostics.append({
            "id": "metadata.non_json_value",
            "severity": "error",
            "schema_keyword": None,
            "instance_path": path,
            "schema_path": "",
            "message": (
                f"Metadata value at {path or '/'} parsed as "
                f"{type(instance).__name__}, which is not a JSON value. "
                "Quote YAML dates and timestamps if they are intended as strings."
            ),
            "details": {"actual_type": type(instance).__name__, "value": str(instance)},
            "fix": None,
        })
    return diagnostics


def validate_artifact(
    *,
    extracted: ExtractedMetadata,
    resolved_schema: ResolvedSchema,
    strict_schema: bool = False,
) -> ValidationResult:
    """
    Validate extracted metadata against a resolved schema and emit
    Canonical Diagnostic Objects (CDOs).
    """
    if extracted.error is not None:
        return ValidationResult(
            artifact_path=extracted.artifact_path,
            schema_id=resolved_schema.identifier,
            diagnostics=[{
                "id": "metadata.malformed",
                "severity": "error",
                "schema_keyword": None,
                "instance_path": "",
                "schema_path": "",
                "message": f"Malformed metadata: {extracted.error}",
                "details": {"parse_error": extracted.error},
                "fix": None,
            }],
        )

    instance = extracted.metadata
    diagnostics = _non_json_diagnostics(instance)
    if diagnostics:
        return ValidationResult(
            artifact_path=extracted.artifact_path,
            schema_id=resolved_schema.identifier,
            diagnostics=diagnostics,
        )

    raw_errors = _validate_instance(
        instance=instance,
        schema=resolved_schema.schema,
    )

    diagnostics = translate_validation_errors_to_cdos(
        errors=raw_errors,
        instance=instance,
        schema=resolved_schema.schema,
    )

    if not _schema_has_assertions(resolved_schema.schema):
        diagnostics.append({
            "id": "schema.no_assertions",
            "severity": "error" if strict_schema else "warning",
            "schema_keyword": None,
            "instance_path": "",
            "schema_path": "",
            "message": (
                "Schema contains no recognized validation assertions; "
                "a pass would establish nothing about the metadata. "
                "Check that the correct schema file was supplied."
            ),
            "details": {},
            "fix": None,
        })

    return ValidationResult(
        artifact_path=extracted.artifact_path,
        schema_id=resolved_schema.identifier,
        diagnostics=diagnostics,
    )
