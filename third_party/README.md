# third_party/

Pinned external checkouts. Contents are git-ignored; this README is not.

## lithobench

The LithoBench reference implementation [L2]. Consumed for data interfaces,
simulator wrappers and evaluation conventions. **Not vendored** - checked out at
a pinned commit recorded in `configs/data/lithobench.yaml`.

```bash
git clone https://github.com/shelljane/lithobench third_party/lithobench
cd third_party/lithobench && git checkout <PINNED_COMMIT>
```

Why pinned rather than vendored or floating: metric definitions, image scales and
process-corner configuration are loaded from this code rather than
reimplemented, so a change here silently changes what our numbers mean. A commit
that is recorded can be compared; a commit that drifts cannot.

Note the upstream caveat that some complex-valued layers misbehave across
multiple GPUs - run those models on a single GPU. This is the same constraint
noted in `src/swm/simulation/fno.py`.
