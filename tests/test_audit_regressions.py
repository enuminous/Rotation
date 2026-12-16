"""Regression tests for SB-ROT-001 defensive-input findings."""
import math
import unittest

from rotation.lab import expansion_rate_squared, phase_winding, rigid_circulation
from rotation.rot004_covariant import GRKinematics, ME056, raychaudhuri_theta_dot


class AuditRegressionTests(unittest.TestCase):
    def test_boolean_winding_is_not_an_integer_input(self):
        with self.assertRaises(TypeError):
            phase_winding(True)
        with self.assertRaises(TypeError):
            phase_winding(False)

    def test_nonfinite_lab_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            expansion_rate_squared(1.0, 0.0, 1.0, math.nan)
        with self.assertRaises(ValueError):
            rigid_circulation(math.inf, 1.0)

    def test_nonfinite_gr_kinematics_are_rejected(self):
        with self.assertRaises(ValueError):
            GRKinematics(1, 0, math.nan, 0, 0).h_squared()
        with self.assertRaises(ValueError):
            raychaudhuri_theta_dot(
                theta=1, shear_sq=math.nan, vorticity_sq=0,
                kappa_rho=1, kappa_p=0, lam=0
            )

    def test_nonfinite_me056_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            ME056(1, 0, 0, 1, math.nan).h_squared()


    def test_evidence_validator_rejects_unknown_source_type(self):
        import json
        import shutil
        import tempfile
        from pathlib import Path
        from scripts.validate_evidence import validate

        repo = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "data").mkdir()
            shutil.copy(repo / "data" / "evidence.json", root / "data" / "evidence.json")
            sources = json.loads((repo / "data" / "sources.json").read_text(encoding="utf-8"))
            sources["sources"][0]["type"] = "unrecognized_type"
            (root / "data" / "sources.json").write_text(json.dumps(sources), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unknown source type"):
                validate(root)

    def test_evidence_validator_works_with_python_assertions_disabled(self):
        from scripts.validate_evidence import validate
        self.assertEqual(validate()["status"], "PASS_SCHEMA_AND_CITATIONS")

    def test_markdown_hygiene_accepts_crlf_and_indented_code(self):
        import tempfile
        from pathlib import Path
        from scripts.check_text_hygiene import find_hygiene_failures

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example.md").write_bytes(b"# Title\r\n\tcode block\r\n")
            self.assertEqual(find_hygiene_failures(root), [])

    def test_markdown_hygiene_rejects_embedded_corruption(self):
        import tempfile
        from pathlib import Path
        from scripts.check_text_hygiene import find_hygiene_failures

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example.md").write_bytes(b"inline\tcorruption\nback\x08space\n")
            failures = find_hygiene_failures(root)
            self.assertEqual(len(failures), 2)
            self.assertIn("embedded tab", failures[0])
            self.assertIn("backspace", failures[1])


if __name__ == "__main__":
    unittest.main()
