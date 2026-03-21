# llm-stability-profiler
Measures behavioral consistency of large language models under prompt variation.

## Why this matters

LLMs can produce different answers to slightly different prompts.  
This tool explores that behavior by generating prompt variants and comparing responses.

## Features

- Generate prompt variations
- Run multiple model responses (mock or real)
- Save structured results to JSON
- Designed for experimentation and analysis

## Example

Input prompt:
Explain the causes of inflation.

Generated variants:
- Please explain: Explain the causes of inflation.
- In simple terms, Explain the causes of inflation.
- Briefly describe Explain the causes of inflation.

## How to run

```bash
python src/cli.py examples/prompts.txt
