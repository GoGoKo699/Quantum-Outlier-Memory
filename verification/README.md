# Finite checks

Use Python 3.10 or later and NumPy. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
All subset instruments, residual Gram ranks and orthogonal-shot formulae verified from n=3 to 10.
Direct spin-sector projections and joint-receiver failure spectra agree for n from 2 to 8.
```

For n from 3 through 10 and every relevant memory dimension, this check constructs all subset projectors. It checks completeness, posterior supports, residual Gram ranks and the orthogonal closed form. Keeping identical failure states after every shot would fail the odd-rank check when m exceeds one. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/memory.md)
