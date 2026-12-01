# Pretty good fractional revival on graphs

Companion code for *Polynomial-time decisions for pretty good fractional revival*, by Davide Colleluori, Independent researcher.

[Read the paper (PDF)](https://github.com/Concretizzare/pgfr-adjacency/releases/download/v1.0.0/paper.pdf) · [LaTeX source](https://github.com/Concretizzare/pgfr-adjacency/releases/download/v1.0.0/paper.tex) · [Release](https://github.com/Concretizzare/pgfr-adjacency/releases/tag/v1.0.0) · [Cite the preprint on Zenodo](https://doi.org/10.5281/zenodo.24701683)

The paper gives a polynomial bit-complexity proof for three decision problems for continuous-time quantum walks on explicit adjacency matrices. For a positive instance it constructs a fixed algebraic target and certified increasing integer times approaching it. The general algorithms and proofs are in the paper. The code here reproduces the ten rational error bounds for the endpoints of the paths with three and four vertices.

## Reproduce the example checks

Run with Python 3.8 or later. The script uses the standard library.

```sh
python3 -B verifica_cammini.py
```

The check uses exact rational intervals for angles and bounds the Frobenius error of the full transition matrix.

## Citation and licenses

See `CITATION.cff` for citation details. The Python code is released under [Apache 2.0](LICENSE). The manuscript PDF and LaTeX source are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The release includes the full manuscript license and file checksums.
