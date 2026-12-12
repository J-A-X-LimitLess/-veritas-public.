# Grok for Builders — project brief

**Project:** Veritas Adjudica (public demonstration)
**Builder:** J.A(X) Limitless
**Stage:** Alpha research prototype
**Public reference:** https://github.com/J-A-X-LimitLess/-veritas-public.

## Problem

AI-generated claims can be persuasive even when the underlying evidence is missing,
ambiguous, or contradictory. Veritas Adjudica explores structured, traceable audits before
AI-generated work is relied upon.

## Proposed use of Grok

Use supported Grok models to assess claims against controlled evidence packets, test
whether model outputs adhere to a simple structured contract, and examine how the
models handle missing evidence. Compare behavior across model versions and send
specific, reproducible failure cases and structured-output feedback to the Grok team.

## Demonstrable now

The public repository includes a dependency-free, synthetic example with local
smoke tests and an optional Grok Responses API adapter. The adapter's HTTP interaction
is tested against a simulated response, not a real service call. No external benchmark
results or performance claims are offered.

## Planned feedback

Record model identifiers, inputs, settings, uncertainty, errors and human corrections.
Freeze a protocol before scored runs; publish only reviewed and appropriately licensed
records. Observe the public project's publication policy.

## Boundary

The commercial evaluator, exact evaluation prompts, private scoring logic and customer
data are not included. This demonstration neither certifies model output nor proves
independent reproducibility of the private Veritas Adjudica evaluator.
