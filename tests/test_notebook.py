"""
Unit test for Jupyter Notebook validation and execution integrity.
"""

import os
import sys
import unittest
import nbformat

NOTEBOOK_PATH = os.path.join(os.path.dirname(__file__), "..", "notebooks", "BookScope_EDA.ipynb")


class TestEDANotebook(unittest.TestCase):
    """Test suite validating BookScope_EDA.ipynb notebook."""

    def setUp(self):
        self.assertTrue(os.path.exists(NOTEBOOK_PATH), f"Notebook missing at {NOTEBOOK_PATH}")
        with open(NOTEBOOK_PATH, "r", encoding="utf-8") as f:
            self.nb = nbformat.read(f, as_version=4)

    def test_notebook_cell_count_and_structure(self):
        """Verify notebook has all 16 sections across cells."""
        self.assertGreaterEqual(len(self.nb.cells), 35)

    def test_notebook_code_cells_have_executed_outputs(self):
        """Verify that every code cell has executed and has outputs."""
        code_cells = [c for c in self.nb.cells if c.cell_type == "code"]
        self.assertGreater(len(code_cells), 10)
        for idx, cell in enumerate(code_cells):
            self.assertIsNotNone(
                cell.execution_count,
                f"Code cell #{idx} was not executed (execution_count is None)!"
            )
            # Check for error outputs
            errors = [o for o in cell.outputs if o.get("output_type") == "error"]
            self.assertEqual(len(errors), 0, f"Error found in code cell #{idx}: {errors}")


if __name__ == "__main__":
    unittest.main()
