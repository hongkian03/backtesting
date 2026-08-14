import contextlib
import io
import json
import unittest
from pathlib import Path

import main


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class BacktestStructureTests(unittest.TestCase):
    def test_shared_factory_processes_all_sample_bars(self):
        output = io.StringIO()
        cerebro = main.create_cerebro()

        with contextlib.redirect_stdout(output):
            cerebro.run()

        self.assertEqual(output.getvalue().count(" - Close: "), 6)

    def test_exploration_notebook_has_executable_plotting_cells(self):
        notebook_path = PROJECT_ROOT / "notebooks" / "01_explore_backtest.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        code = "\n".join(
            "".join(cell["source"])
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )

        self.assertEqual(notebook["nbformat"], 4)
        self.assertIn("create_cerebro", code)
        self.assertIn("plt.plot", code)


if __name__ == "__main__":
    unittest.main()
