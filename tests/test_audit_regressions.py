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


if __name__ == "__main__":
    unittest.main()
