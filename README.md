# Energy differences in metastable vortex crystals

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers including supervision and computing resources.

[18-page proof for review](proof.pdf) · [Text](proof.md) · [Selected pairs](crystals.pdf) · [Research records](development.jsonl)

Can the energy difference between a local and a global minimum remain proportional to the number of identical vortices in a quadratic trap? Our note gives an order-N bound, a bulk criterion, a separate construction of unstable multiple-ring equilibria, and certified finite examples. The limit in question remains open.

## Certificates

Python 3.12.3; use assertions. Run in this directory.

~~~sh
python -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1
OPENBLAS_NUM_THREADS=1 python verify.py
python negative.py
OPENBLAS_NUM_THREADS=1 python audit.py
~~~

[verify.py](verify.py) checks [pairs.json](pairs.json) by ball arithmetic. It accepts a replacement filename. See page 15 of the note for the deduction from the finite inequalities to strict local minima modulo rotation. A floating-point factorization supplies a trial matrix, checked again by ball arithmetic. A failure does not prove instability.

Use the eight sizes on page 16 in order. Each row has size n and two flat integer lists low, high of alternating real and imaginary coordinates in units of 10 to the power −36. Positive integers lo and hi assert strict bounds on one million times the gap per vortex. [negative.py](negative.py) exercises the rejection paths. [audit.py](audit.py) is a floating-point cross-check via complex singular values and a virial identity. Only the energy differences are certified, not the global optimality of either member.

## Optional diagnostics and regeneration

~~~sh
python -m pip install mpmath==1.3.0 matplotlib==3.11.2
python rings.py
python plot.py
~~~

[rings.py](rings.py) prints orbit order, initial representative residual, maximum chart displacement, direct force residual, minimum spacing, and a radial Hessian quotient. It tests the different, unstable ring construction of pages 12–14. [plot.py](plot.py) writes crystals.pdf and preview.png.

In a scratch copy, [search.py](search.py) writes raw numerical candidates, then [refine.py](refine.py) **overwrites pairs.json**. Use OPENBLAS_NUM_THREADS=1 for both. Search results may depend on the platform and convergence tolerances. Verify any new data before use. No regeneration is needed to check the supplied certificates.

To rebuild the note with Pandoc, New TX, Source Sans Pro and the supplied plot:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing. The records contain selected excerpts.
