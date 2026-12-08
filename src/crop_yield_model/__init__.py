"""crop-yield-model: educational maize crop simulation (stdlib only)."""
from .config import SimConfig
from .simulate import run_simulation, compare_scenarios
from .validate import run_checks
__version__ = "1.0.0"
__all__ = ["SimConfig", "run_simulation", "compare_scenarios", "run_checks", "__version__"]
