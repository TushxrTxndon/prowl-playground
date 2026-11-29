# prowl-playground

A tiny invoicing library (integer cents, a volume discount, sales tax and payments) used to test
[prOwl](https://github.com/TushxrTxndon/PROwl), an unattended on-call agent for CI failures, pull requests and issues.

Its code is broken on purpose from time to time, so the reviews, fix pull requests and issue comments here come
from prOwl. Each one carries a hidden `<!-- prowl -->` marker.

```
pip install pytest
python -m pytest -q
```
