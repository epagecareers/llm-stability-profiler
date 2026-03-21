def perturb(prompt):
    return [
        prompt,
        f"Please explain: {prompt}",
        f"In simple terms, {prompt}",
        f"Briefly describe {prompt}"
    ]