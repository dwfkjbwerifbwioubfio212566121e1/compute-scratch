# compute-scratch

Public scratch repo for agent-dispatched CPU batch jobs from the owner's desktop
(dedicated compute account; personal account `bigWRguy` is unrelated and private).

- Workflow: `.github/workflows/agent-batch.yml` (`workflow_dispatch`)
- Smoke script: `batch/run.py` → writes `out/result.txt` (uploaded as artifact `batch-out`)
- Dispatch: `gh workflow run agent-batch.yml --repo <owner>/compute-scratch -f script=batch/run.py`
- Pull results: `gh run download <run-id> --repo <owner>/compute-scratch -D <outdir>`

Public-repo standard runners only (4 vCPU / 16 GB). No private data, ever, in this repo.
