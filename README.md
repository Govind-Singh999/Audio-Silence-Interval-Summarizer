# Audio Silence Interval Summarizer

**GOVIND AI LABS — Govind Singh Kushwah**

Compute speech coverage, silence intervals and longest pause from fictional timestamped speech segments.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Fictional data only. Caller supplies speech intervals in integer milliseconds; merges touching and overlapping intervals. Does not perform audio analysis or voice activity detection on raw audio.

## Research Context and Attribution

- [livekit/agents](https://github.com/livekit/agents) — previously reported license metadata: Apache-2.0; research reference only.
- [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) — previously reported license metadata: BSD-2-Clause; research reference only.
- [FoloUp/FoloUp](https://github.com/FoloUp/FoloUp) — previously reported license metadata: MIT; research reference only.

Independently written with AI assistance; no upstream source, data, models or assets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

9 local tests passed, including CLI demo and malformed input. See TEST_REPORT.txt. GitHub CI configured, not remotely verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
