import argparse
from pathlib import Path
from perturb import perturb
from runner import run_model
import json

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input")
    parser.add_argument("--model", default="mock")
    args = parser.parse_args()

    input_path = Path(args.input)

    if not input_path.exists():
        print(f"Error: file not found: {input_path}")
        return

    prompts = input_path.read_text(encoding="utf-8").splitlines()
    prompts = [p.strip() for p in prompts if p.strip()]

    all_results = []

    for prompt in prompts:
        variations = perturb(prompt)
        prompt_result = {
            "original_prompt": prompt,
            "variants": []
        }

        for variant in variations:
            response = run_model(variant, model=args.model)

            prompt_result["variants"].append({
                "variant": variant,
                "response": response
            })

        all_results.append(prompt_result)

    output_path = Path("results.json")
    output_path.write_text(json.dumps(all_results, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Saved results to {output_path}")

if __name__ == "__main__":
    main()