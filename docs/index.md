# rat-trig

**Exact rational trigonometry in Python.** Quadrance (squared distance) and
spread (squared sine) replace distance and angle, so all computations stay
rational — no square roots, no transcendental functions.

```{code-block} console
pip install rat-trig
```

```{code-block} python
from fractions import Fraction
from rat_trig import archimedes, quad, spread

quad([3, 4])                                  # 25
spread([1, 2], [3, 4])                        # Fraction(4, 125)
archimedes(Fraction(1, 2), Fraction(1, 4), Fraction(1, 6))  # Fraction(23, 144)
```

## Contents

```{toctree}
:maxdepth: 2

Overview <readme>
Contributions & Help <contributing>
License <license>
Authors <authors>
Changelog <changelog>
Module Reference <api/modules>
```

## Indices and tables

- {ref}`genindex`
- {ref}`modindex`
- {ref}`search`
