# AI Response Evaluation Assistant

## Goal

Compare and evaluate two AI-generated responses based on predefined quality metrics.

## Inputs

- Prompt
- Response A
- Response B

## Evaluation Metrics

### Word Count Analysis

Count the number of words in each response and compare them.

### Keyword Coverage

Check whether important keywords from the prompt are present in each response. Calculate a keyword coverage score based on matched keywords.

### Response Length

Compare the length of responses.

### Keyword-Based Relevance

Measure how well the response addresses the prompt.

## Output

Return a structured evaluation report.

### Example

{
    "response_a": {
        "word_count": 120,
        "keyword_score": 4
    },
    "response_b": {
        "word_count": 90,
        "keyword_score": 2
    }
}

## Version 1 Scope

Estimate relevance based on keyword overlap between the prompt and response.

## Future Enhancements

- Fluency scoring
- Helpfulness scoring
- Localization scoring
- LLM-based evaluation
- Web interface using Streamlit