"""
rat_trig - Rational Trigonometry

A Python implementation of Norman Wildberger's Rational Trigonometry,
which replaces traditional trigonometry concepts with quadrance (squared
distance) and spread (squared sine of angle) for exact rational calculations.

Main functions:
- archimedes: Calculate the quadrea of a triangle
- cross: Calculate the cross product of two vectors
- dot: Calculate the dot product of two vectors
- quad: Calculate the quadrance of a vector
- spread: Calculate the spread between two vectors
- spread_law: Apply the law of spreads to a triangle
- triple_quad_formula: Apply the triple quad formula
"""

from importlib.metadata import PackageNotFoundError, version

from .trigonom import archimedes as archimedes
from .trigonom import cross as cross
from .trigonom import dot as dot
from .trigonom import quad as quad
from .trigonom import spread as spread
from .trigonom import spread_law as spread_law
from .trigonom import triple_quad_formula as triple_quad_formula

__all__ = [
    "archimedes",
    "cross",
    "dot",
    "quad",
    "spread",
    "spread_law",
    "triple_quad_formula",
    "__version__",
]

try:
    __version__ = version("rat-trig")
except PackageNotFoundError:  # pragma: no cover - only in a source tree
    __version__ = "unknown"
