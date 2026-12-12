# Code Generation Plan - Module 1

## File: `gemini_client.py`

### Step 1: Add the retry decorator to `call_gemini()`
- [x] Add `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` above the function (below the existing `@traceable` line)
- This makes tenacity retry the entire function up to 3 times, waiting 1 second before retry #2 and 2 seconds before retry #3

### Step 2: Create timing wrapper
- [x] Add `start_time = time.time()` at the beginning of the function body
- [x] Add `duration = time.time() - start_time` just before the return statement
- This measures the total time including all retry attempts and waits

### Step 3: Create the Gemini client
- [x] Add `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- This reads the API key from the environment variable (never print or log it)

### Step 4: Call the Gemini API
- [x] Create the config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- This sends the user's question with the system instruction to Gemini

### Step 5: Extract the reply text
- [x] Get the text: `reply = response.text if hasattr(response, 'text') and response.text else ""`
- This handles cases where Gemini returns no text (returns empty string as specified)

### Step 6: Extract token counts from usage_metadata
- [x] Read `response.usage_metadata.prompt_token_count` → `input_tokens`
- [x] Read `response.usage_metadata.candidates_token_count` → `output_tokens`
- [x] Read `response.usage_metadata.total_token_count` → `total_tokens`
- [x] Build the usage dict: `{"input_tokens": ..., "output_tokens": ..., "total_tokens": ...}`
- These are the real token counts Gemini charged for; never estimate or invent them

### Step 7: Build and return the result dictionary
- [x] Return a dict with three keys:
  - `"reply"`: the answer text (or empty string)
  - `"usage_metadata"`: the token counts dict
  - `"duration"`: the total time in seconds
- This is the format that `handler.py` and the `@traceable` decorator expect

### Step 8: Add exception handling for retry exhaustion
- [x] Wrap the client creation and API call in a try-except block
- [x] Catch any exception after tenacity has exhausted all retries
- [x] Raise `GeminiAPIError` with the exception's message
- Note: Tenacity will automatically retry on any exception, then raise the last exception if all attempts fail. We catch that final exception and convert it to `GeminiAPIError`.

### Step 9: Remove the NotImplementedError
- [x] Delete the line `raise NotImplementedError("Module 1: fill in call_gemini()")`

---

## Expected Code Structure

```python
@traceable(...)  # existing decorator - don't change
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
def call_gemini(message_text: str, system_instruction: str) -> dict:
    """..."""  # existing docstring - don't change
    start_time = time.time()
    
    try:
        # Create client
        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        
        # Call API
        config = types.GenerateContentConfig(system_instruction=system_instruction)
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=message_text,
            config=config
        )
        
        # Extract reply
        reply = response.text if hasattr(response, 'text') and response.text else ""
        
        # Extract token counts
        usage_metadata = {
            "input_tokens": response.usage_metadata.prompt_token_count,
            "output_tokens": response.usage_metadata.candidates_token_count,
            "total_tokens": response.usage_metadata.total_token_count
        }
        
        # Calculate duration
        duration = time.time() - start_time
        
        # Return result
        return {
            "reply": reply,
            "usage_metadata": usage_metadata,
            "duration": duration
        }
    
    except Exception as e:
        # After 3 failed attempts, raise GeminiAPIError
        raise GeminiAPIError(f"Gemini API call failed: {str(e)}")
```

---

## Verification After Implementation

After writing the code, I will:
1. Run `uv run pytest tests/test_module1.py` - expect all tests to pass (live test skipped)
2. Run `uv run ask.py "What is FinnacleDesk?" --as E012` - expect reply with token counts > 0
3. Run `uv run check.py` - expect all 7 checks to pass
