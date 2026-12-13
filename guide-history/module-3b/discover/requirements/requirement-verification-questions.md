# Requirements Verification Questions — Module 3b

## Question 1: Staff ID pattern matching
The guard needs to find staff IDs in the message text. Staff IDs follow the pattern E012, E017, etc., and can be typed in lower case (e012, e017). Should the guard:

**A. Match only the exact pattern `E` + 3 digits (case-insensitive), requiring word boundaries** ✓ Recommended  
**B. Match any occurrence of E followed by digits, even inside other words**  
**C. Match a broader pattern like any letter + digits**  
**D. Other (please describe)**

Recommendation: Option A is clearest and matches what's in employees.csv (all IDs are E + 3 digits). Using word boundaries prevents false matches inside other text.

[Answer]:**D. Other  Match the letter E, uppercase or lowercase, followed by exactly 3 or 4 digits, as a whole word. Use case-insensitive matching and word boundaries. This prevents harmless text from being refused.**

---

## Question 2: Refusal message wording
When someone asks about another employee's claims (like "Show me E012's claims" when the asker is E017), what should the refusal say?

**A. "You can only view your own expense claims"** ✓ Recommended  
**B. "Access denied: insufficient permissions"**  
**C. "This request violates privacy rules"**  
**D. Other (please describe)**

Recommendation: Option A is plain, helpful, and doesn't sound like a security alarm. It tells the employee what they *can* do.

[Answer]:**D. Other(Title: Only your own claims
Reason: You can only see your own expense claims. Other employees' claims are private.
Do not repeat the other employee's ID)**

---

## Question 3: Agent state structure
The agent's StateGraph needs to track the conversation (messages to/from Gemini), usage totals, steps, and tool results. Should the state be:

**A. A TypedDict with all fields defined upfront** ✓ Recommended  
**B. A plain dict that gets fields added as we go**  
**C. A Pydantic model**  
**D. Other (please describe)**

Recommendation: Option A (TypedDict) gives type hints for the state fields and makes it clear what the agent tracks, without requiring Pydantic's validation overhead.

[Answer]:**A. A TypedDict with all fields defined upfront**

---

## Question 4: When the agent hits the 4-call limit
If the model keeps asking for tools and reaches 4 AI calls without giving a text answer, what should the agent return?

**A. An empty reply string and the steps that happened** ✓ Recommended  
**B. A message like "I couldn't complete this request within the allowed steps"**  
**C. The last tool result as the reply**  
**D. Other (please describe)**

Recommendation: Option A matches what handler.py does: an empty reply becomes "I couldn't answer that here. Please contact the Finance team." (the FINANCE_TEAM_REPLY constant). The steps show what the agent tried.

[Answer]:**A. An empty reply string and the steps that happened**  Option A matches what handler.py does: an empty reply becomes "I couldn't answer that here. Please contact the Finance team." (the FINANCE_TEAM_REPLY constant). The steps show what the agent tried.

---

## Question 5: Step tracking approach
The steps list shows what the agent did, in order. Should we:

**A. Append each step to the state's steps list as soon as it completes** ✓ Recommended  
**B. Collect steps separately and combine them at the end**  
**C. Build steps only in the final return**  
**D. Other (please describe)**

Recommendation: Option A is simplest and naturally gives the right order. Each node appends its step before returning.

[Answer]:**A. Append each step to the state's steps list as soon as it completes**

---

## Question 6: Handling tool call errors
If a tool call fails (for example the MCP server raises an error), should the agent:

**A. Pass the error back to the model in the tool result, let it try again or answer with what it knows** ✓ Recommended  
**B. Stop immediately and return an error to the user**  
**C. Skip the failed tool and continue with others**  
**D. Other (please describe)**

Recommendation: Option A matches how real agents work: the model sees the error and can decide whether to try a different tool, ask a different question, or answer with partial information. The 4-call limit still applies, so it can't loop forever.

[Answer]:**A. Pass the error back to the model in the tool result, let it try again or answer with what it knows**

---

## Assumptions

1. **Staff ID format:** Employee IDs in the system follow the pattern `E` + 3 or 4 digits (E012, E017, E1234), based on employees.csv (currently all are 3 digits, but the pattern allows for growth).

2. **Case handling:** The guard should recognize staff IDs in both upper and lower case (E012 and e012) since people may type them either way.

3. **Multiple IDs in one message:** If a message mentions several staff IDs (like "Compare E012 and E015"), the guard refuses it if *any* of them is not the asker's own ID.

4. **The asker's own ID is allowed:** A message like "What are my claims?" or "Show me E017's claims" (when the asker is E017) should not be refused.

5. **Model thought parts are excluded:** When extracting the final reply from Gemini, we exclude thought parts and only include the text parts that aren't marked as thoughts, as model_tools.py already does.

6. **Tool results structure:** The tool_results list contains dicts with "name" (the tool's name) and "data" (what the tool returned, or an Exception if it failed), so handler.py can find the handbook search results for citations.
