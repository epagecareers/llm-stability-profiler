def run_model(prompt, model="mock"):
    if model == "mock":
        return f"[MOCK RESPONSE to: {prompt}]"

    elif model == "openai":
        import os
        from openai import OpenAI

        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            return "[ERROR: OPENAI_API_KEY not set]"

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-5-mini",
            input=prompt
        )
        return response.output_text

    else:
        return "[ERROR: unknown model]"