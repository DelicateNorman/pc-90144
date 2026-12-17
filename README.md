# PC-90144 · Equal decompositions of quantum channels

[Problem and sources](https://github.com/OpenRSI-Foundation/physics-commons/issues/1784) · [proof PDF](proof.pdf) · [proof text](proof.md) · [earlier solution #2022](https://github.com/OpenRSI-Foundation/physics-commons/issues/2022)

For input dimension $d$, output dimension $n$ and Choi rank $r$, we prove the strong Ruskai–Audenaert decomposition whenever $r^2\le d^2+2dn$. For $n=2^a b$ with $b$ odd we obtain the stronger sufficient condition
$$
r\le d+2^a\big(\lfloor\sqrt{d^2+2db}\rfloor-d+1\big)-1.
$$
In particular **$r\le d+n-1$ suffices for power-of-two output**. Separately, any channel of rank $d+s$ with $s\ge0$ is an equal mixture of at most $2^{\lceil\log_2(s+1)\rceil}$ channels of Choi rank at most $d$, with the count not tied to the output dimension.

This is a partial solution. For three-dimensional input and output the result recovers rank five, without settling ranks six through nine. The rank bounds are guarantees, not necessary conditions. The proof uses a continuous family of regularized optimizers, Dold's theorem, two-sided variations on supports, and induction. The claims concern existence; we do not give a universal algorithm to find the parts.

## Checking the examples

The question is marked for expert verification. The theorem and all mathematical references are in the proof. [checks.py](checks.py) independently tests the integer cutoffs against the variation counts. It also constructs five exact rational examples at the displayed thresholds for three-dimensional input. Signed shift isometries give rank-one Choi matrices, combined in proportions 20:2:1 within each summand. The independent rank, marginal and mean checks use exact arithmetic. The reported negative partial-transpose forms test the vector $|0,1\rangle-|1,0\rangle$ and exclude classical–quantum and quantum–classical examples. These examples illustrate the bounds, not generic channel decompositions.

Use Python 3.12 with SymPy and, for the optional proposal check, NumPy. Run `python3 -B checks.py` or reproduce [check_output.txt](check_output.txt) including the upstream checks with:

~~~sh
curl -fsSL https://raw.githubusercontent.com/QingyunQian/OpenProblemHunter/a45bf1447b1f8688c9db51ea4e966d96c4eb8f49/proposals/audenaert-ruskai-choi-rank/verify.py -o proposed_verify.py
python3 -B checks.py proposed_verify.py
~~~

The script verifies the pinned digest before loading the external verifier. This optional numerical check is for specific decompositions only. See [log.md](log.md) for the checks and their limits, and [trace/actions.jsonl](trace/actions.jsonl) for the redacted record of technical calls, output excerpts and drafting steps in UTC. These are selected records for this problem only.

## Credit and license

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each through supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, proofs, tests and drafting. Our text and data are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and our code is under [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). External works remain under their respective terms.
