"""Regression tests for the catalogue exception ledger and its consumers."""

import argparse
import importlib.util
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import catalogue_exceptions


def record(repo="Demo", kind="no_artwork", **overrides):
    base = {
        "repo": repo,
        "kind": kind,
        "reason": "test",
        "approved_by": "owner",
        "approved_at": "2026-01-01",
        "expires_at": "2027-01-01",
        "evidence": "https://example.com/evidence",
    }
    base.update(overrides)
    return base


def ledger(exceptions, omitted=None):
    return {
        "schema": 1,
        "omitted_tags": omitted or ["aikit", "python"],
        "exceptions": exceptions,
    }


class CatalogueExceptionLedgerTests(unittest.TestCase):
    def load(self, payload, **kwargs):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "catalogue-exceptions.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            return catalogue_exceptions.load(path, **kwargs)

    def test_valid_ledger_splits_kinds(self):
        data = self.load(ledger([
            record("Merklock", "external_site", site="merklock"),
            record("Harness-Lab", "no_artwork"),
            record("Old", "omit"),
        ]))
        self.assertEqual(set(data["external_site"]), {"Merklock"})
        self.assertEqual(set(data["no_artwork"]), {"Harness-Lab"})
        self.assertEqual(set(data["omit"]), {"Old"})
        self.assertEqual(set(data["omitted_tags"]), {"aikit", "python"})

    def test_expired_exception_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "expired"):
            self.load(ledger([record(expires_at="2026-01-01")]), today=date(2026, 12, 13))

    def test_missing_approver_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "approved_by"):
            self.load(ledger([record(approved_by="")]))

    def test_external_site_needs_a_site(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "needs a site"):
            self.load(ledger([record(kind="external_site")]))

    def test_unknown_kind_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "unknown exception kind"):
            self.load(ledger([record(kind="ignore")]))

    def test_duplicate_repo_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "more than one"):
            self.load(ledger([record(), record(kind="omit")]))

    def test_bad_evidence_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "https"):
            self.load(ledger([record(evidence="http://example.com")]))

    def test_unknown_field_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "unknown fields"):
            self.load(ledger([record(note="extra")]))

    def test_expiry_precedes_approval_fails_closed(self):
        with self.assertRaisesRegex(catalogue_exceptions.CatalogueExceptionError, "precedes"):
            self.load(ledger([record(approved_at="2026-12-13", expires_at="2026-01-01")]))


class MediaToolExceptionTests(unittest.TestCase):
    def module(self):
        spec = importlib.util.spec_from_file_location(
            "build_dossier_media_exc", ROOT / "tools" / "build_dossier_media.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_check_skips_no_artwork_and_still_fails_unexempt(self):
        module = self.module()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".aikit").mkdir()
            (root / "tests" / "metadata").mkdir(parents=True)
            (root / "docs" / "media").mkdir(parents=True)
            (root / ".aikit" / "catalogue-exceptions.json").write_text(
                json.dumps(ledger([record("Demo", "no_artwork")])), encoding="utf-8"
            )
            (root / "docs" / "media" / "logos.json").write_text(
                json.dumps({"schema": 1, "logos": {}}), encoding="utf-8"
            )
            metadata = root / "tests" / "metadata" / "repositories.json"
            metadata.write_text(
                json.dumps({"repositories": [{"name": "Demo"}]}), encoding="utf-8"
            )

            old = (module.ROOT, module.MEDIA, module.METADATA, catalogue_exceptions.DEFAULT_PATH)
            module.ROOT = root
            module.MEDIA = root / "docs" / "media"
            module.METADATA = metadata
            catalogue_exceptions.DEFAULT_PATH = root / ".aikit" / "catalogue-exceptions.json"
            try:
                self.assertEqual(module.command_check(argparse.Namespace()), 0)
                metadata.write_text(
                    json.dumps({"repositories": [{"name": "Normal"}]}), encoding="utf-8"
                )
                self.assertEqual(module.command_check(argparse.Namespace()), 1)
            finally:
                (module.ROOT, module.MEDIA, module.METADATA, catalogue_exceptions.DEFAULT_PATH) = old


if __name__ == "__main__":
    unittest.main()
