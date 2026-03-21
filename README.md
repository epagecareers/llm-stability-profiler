# llm-stability-profiler
Measures behavioral consistency of large language models under prompt variation.


## Ecosystem

This tool is one component of a two-part LLM evaluation pipeline.
`llm-stability-profiler` measures *where* model outputs vary under prompt changes;
`hallucination-audit` evaluates *whether* those outputs are grounded in evidence.
Used together, they support reproducible, end-to-end AI output auditing.

## Why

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
```
python src/cli.py examples/prompts.txt
```
 or
 ```
python src/cli.py examples/prompts.txt --model mock
```

## Output
Results are saved to
results.json

## Project Structure
```
src/
  cli.py        # main entry point
  perturb.py    # prompt variations
  runner.py     # model interface

examples/
  prompts.txt   # sample prompts
```
## Notes

- Default mode uses mock responses
- Real model integration is optional
- Designed for experimentation and future expansion
