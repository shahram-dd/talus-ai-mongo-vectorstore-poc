import json
import os
from typing import List

from openai import OpenAI
from prompts import QUERY_TRANSFORM_PROMPT


openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def get_embedding(text, model="text-embedding-3-small") -> List[float]:
    """
    Generates an embedding for the given text using the specified model.
    By default using 1536 dims text-embedding-3-small
    """
    response = openai_client.embeddings.create(
        model=model,
        input=text,
    )

    return response.data[0].embedding


def transform_query_with_llm(user_query, llm_client) -> dict:
    """
    Uses an LLM to transform a natural language query into a
    structured JSON for hybrid search.
    """
    # print(f"Transforming query: '{user_query}'")
    try:
        response = llm_client.chat.completions.create(
            model="gpt-5-mini", # Or your preferred model
            messages=[
                {"role": "system", "content": QUERY_TRANSFORM_PROMPT},
                {"role": "user", "content": user_query}
            ],
            response_format={"type": "json_object"}
        )
        json_string = response.choices[0].message.content
        return json.loads(json_string)
    except Exception as e:
        print(f"Error in LLM query transformation: {e}")
        # Fallback for simple queries: just use the query as-is
        return {"semantic_query": user_query, "filters": {}}