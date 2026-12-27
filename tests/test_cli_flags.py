import json
from pathlib import Path

from typer.testing import CliRunner

from stamp.cli.main import cli as app

runner = CliRunner()
SCHEMA = {"type": "object", "additionalProperties": False,
          "required": ["title"], "properties": {"title": {"type": "string"}}}


def _setup(tmp_path):
    schema = tmp_path / "schema.json"
    schema.write_text(json.dumps(SCHEMA))
    good = tmp_path / "good.md"
    good.write_text("---\ntitle: Hello\n---\nbody\n")
    bad = tmp_path / "bad.md"
    bad.write_text("---\ninternal_id: x\n---\nbody\n")
    return schema, good, bad


def test_remediation_flag_no_traceback(tmp_path):
    schema, good, bad = _setup(tmp_path)
    for f, code in [(good, 0), (bad, 1)]:
        r = runner.invoke(app, ["validate", "run", str(f),
                                "--schema", str(schema), "--remediation"])
        assert r.exit_code == code, r.output
        assert "Traceback" not in r.output
        json.loads(r.output)


def test_fix_proposals_flag_no_traceback(tmp_path):
    schema, good, bad = _setup(tmp_path)
    for f, code in [(good, 0), (bad, 1)]:
        r = runner.invoke(app, ["validate", "run", str(f),
                                "--schema", str(schema), "--fix-proposals"])
        assert r.exit_code == code, r.output
        assert "Traceback" not in r.output
        json.loads(r.output)


def test_repo_malformed_frontmatter_fails(tmp_path):
    schema, good, _ = _setup(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "good.md").write_text(good.read_text())
    (repo / "malformed.md").write_text("---\ntitle: [unclosed\n---\nbody\n")
    (repo / "plain.md").write_text("no metadata\n")
    r = runner.invoke(app, ["validate", "repo", str(repo),
                            "--schema", str(schema)])
    assert r.exit_code == 1, r.output
    out = json.loads(r.output)
    assert out["failed"] == 1 and out["passed"] == 1


def test_repo_declared_null_frontmatter_fails(tmp_path):
    # Declared YAML null (and an empty block) parses to None, but it is
    # declared metadata: repo mode must fail it like single-file mode,
    # while a file with no front matter at all stays ignored.
    schema, good, _ = _setup(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "good.md").write_text(good.read_text())
    (repo / "null.md").write_text("---\nnull\n---\nbody\n")
    (repo / "empty.md").write_text("---\n---\nbody\n")
    (repo / "plain.md").write_text("no metadata\n")

    single = runner.invoke(app, ["validate", "run", str(repo / "null.md"),
                                 "--schema", str(schema)])
    assert single.exit_code == 1, single.output

    r = runner.invoke(app, ["validate", "repo", str(repo),
                            "--schema", str(schema)])
    assert r.exit_code == 1, r.output
    out = json.loads(r.output)
    assert out["failed"] == 2 and out["passed"] == 1
    assert out["total_artifacts"] == 3


def test_npo_schema_is_valid_json_schema():
    from jsonschema import Draft202012Validator
    path = Path(__file__).resolve().parents[1] / "schemas" / "npo-v1.schema.json"
    Draft202012Validator.check_schema(json.loads(path.read_text()))


def test_single_malformed_frontmatter_fails_even_permissive_schema(tmp_path):
    schema = tmp_path / "schema.json"; schema.write_text("{}")
    f = tmp_path / "bad.md"; f.write_text("---\ntitle: [\n---\nbody\n")
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema)])
    assert r.exit_code == 1, r.output
    assert json.loads(r.output)[0]["id"] == "metadata.malformed"


def test_single_html_comment_malformed_fails(tmp_path):
    schema = tmp_path / "schema.json"; schema.write_text("{}")
    f = tmp_path / "bad.py"; f.write_text('"""\n<!--\ntitle: [\n-->\n"""\n')
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema)])
    assert r.exit_code == 1, r.output


def test_unquoted_yaml_date_diagnostic_no_traceback(tmp_path):
    schema, _, _ = _setup(tmp_path)
    f = tmp_path / "date.md"; f.write_text("---\ntitle: Hello\ncreated: 2026-02-19\n---\nbody\n")
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema)])
    assert r.exit_code == 1, r.output
    assert "Traceback" not in r.output
    assert json.loads(r.output)[0]["id"] == "metadata.non_json_value"


def test_quoted_yaml_date_passes_string_schema(tmp_path):
    schema = tmp_path / "schema.json"
    schema.write_text(json.dumps({"type": "object", "properties": {"created": {"type": "string"}}}))
    f = tmp_path / "date.md"; f.write_text('---\ncreated: "2026-02-19"\n---\nbody\n')
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema)])
    assert r.exit_code == 0, r.output


def test_schema_without_assertions_warns_and_strict_fails(tmp_path):
    schema = tmp_path / "catalog.json"; schema.write_text(json.dumps({"principles": [{"name": "x"}]}))
    f = tmp_path / "page.md"; f.write_text("---\nname: x\n---\nbody\n")
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema)])
    assert r.exit_code == 0, r.output
    assert json.loads(r.output)[0]["severity"] == "warning"
    r = runner.invoke(app, ["validate", "run", str(f), "--schema", str(schema), "--strict-schema"])
    assert r.exit_code == 1, r.output


def test_repo_zero_governed_files_warns(tmp_path):
    schema, _, _ = _setup(tmp_path)
    repo = tmp_path / "repo"; repo.mkdir(); (repo / "plain.md").write_text("plain\n")
    r = runner.invoke(app, ["validate", "repo", str(repo), "--schema", str(schema)])
    assert r.exit_code == 0, r.output
    assert json.loads(r.output)["warnings"]
