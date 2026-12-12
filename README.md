# Veritas Adjudica — public research record

Veritas Adjudica is an alpha-stage project exploring ways to audit claims in AI-generated responses against supplied evidence. We are developing a traceable workflow for recording claims, uncertainty, disagreements, human corrections, and known failures.

## Current status

Batch 1 is reported human-verified closed in the internal project records. That milestone concerns the integrity of the recording and correction workflow. Its underlying records are not published here, and it does not establish evaluator accuracy, calibration, commercial value, or superiority over other systems.

Batch 2 is being designed as a controlled cross-model study. Its protocol is a draft until a numbered version and commit are frozen before scored runs. There are no published Batch 2 results yet.

## What we plan to share

Versioned test protocols, original or properly licensed evidence packets, definitions and denominators for reported measures, selected response and audit records after review, human adjudications, correction notices, and limitations. Private evaluator prompts, proprietary implementation, credentials, personal data, and unreleased internal ledgers are outside this repository.

The published materials may allow others to inspect individual cases and judgments. They will not by themselves enable independent reproduction of a closed evaluator.

## Principle

Failure is useful only when it becomes traceable correction.

## Releases

No benchmark claim should be treated as verified until its protocol, data provenance, human adjudication, and limitations are published together. Follow the [publication policy](PUBLICATION.md) for release criteria.

## Standalone public demo (v0.1.0)

This small, independently written example demonstrates how an AI model could assess a
single claim against a supplied evidence packet and emit a machine-checkable record.
It is **not** the private Veritas evaluator and does not expose its prompts, scoring
weights, source code, or internal data.

### Run locally

Python 3.10+ is required; no third-party packages are needed.

```bash
git clone https://github.com/J-A-X-LimitLess/-veritas-public.
cd ./-veritas-public.
python3 veritas_demo.py
python3 -m unittest discover -s tests -v
```

The default offline run uses three canned, synthetic examples to exercise supported,
contradicted and insufficient-evidence outcomes. Passing these examples demonstrates
format and workflow behavior, not AI accuracy.

### Try the Grok integration

Set your own xAI API key securely in your terminal environment. Choose a model ID
available to your xAI account. The following command makes live, potentially billable
requests for the three fictional examples:

```bash
# XAI_API_KEY must already be set in your environment.
python3 veritas_demo.py --provider grok --model YOUR_AVAILABLE_GROK_MODEL_ID
```

The adapter uses the [xAI Responses API](https://docs.x.ai/developers/rest-api-reference/inference/responses).
The expected label is kept local and excluded from the model request. Evidence IDs and
response structure are checked before emitting a result. No output files are written
automatically; redirects may be used to retain a local run. Live model output is not
guaranteed to be valid JSON, and the demo rejects malformed responses. The live
adapter has been tested with a mocked API response; actual Grok execution remains
to be verified with an authorized key.

**Privacy:** only use synthetic or approved nonconfidential inputs with live providers.
Never submit personal, clinical, customer or unpublished research information.

### Builder roadmap

- [x] Standalone offline demo and response validation
- [x] Optional Grok API adapter with mocked integration test
- [ ] Verify actual Grok API behavior across model versions
- [ ] Freeze a controlled cross-model protocol before scored trials
- [ ] Perform independent human adjudication and document disagreements
- [ ] Publish reviewed protocols, evidence and corrections where permitted

This public project is maintained by J.A(X) Limitless. Public visibility does not
grant an open-source license; the private commercial evaluator remains proprietary.
