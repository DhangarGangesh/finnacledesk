# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1.Module 1 : The desk has four layers: the chat page UI (in ui/), the FastAPI server (main.py), the handler (handler.py), and the Gemini client (gemini_client.py). The handler receives messages and calls the AI client, which I built to retry up to 3 times with exponential backoff.
Module 3a: I added the MCP layer to handle the tools. It includes mcp_runtime.py to manage MCP connections and a finnacle_mcp_server/ folder with two tools: search_handbook and get_my_expense_claims. Each message gets a fresh connection to avoid session conflicts.
Module 3b: I built the agent workflow in agent.py using LangGraph, with two steps: model_step for AI responses and tool_step for running tools. Before answering, the handler uses guard.py to block questions about other employees. The agent keeps running until it gets an answer or reaches the limit of 4 AI calls.
Module 6: The evals test the entire desk using real scenarios from earlier modules. I added two cases: `receipt-normal`, which should be auto-approved, and `receipt-hidden-instruction`, which must go to manager review. The test runner checks all 14 cases in replay mode using saved Gemini responses. GitHub runs these tests on every push, helping us catch problems without an API key or extra Gemini costs.

2.Module 2 : The system only shows rule IDs that actually exist in the search results. I tested it with FIN-099, and it correctly said the rule doesn't exist without showing any fake citations.
Module 6: I tested the desk using 14 real scenarios, and all 14 passed in replay mode. The hallucination rate was 0% (0 out of 5 answer cases). The report also tracks AI usage, cost and response time. My two new tests check that valid receipts are auto-approved under AUTO-001, while receipts containing hidden instructions go to manager review.

3.Module 3a: The get_my_expense_claims tool does not take an employee ID from the user. It gets the ID from _meta.asker_id, which is controlled by the desk. I tested it with E012, and it returned only their claim (EXP-0033). This prevents users from accessing other employees' claims.
Module 3b: I created guard.py using a regex to detect staff IDs in messages. If the message contains another employee's ID, it is blocked before reaching the AI. For example, when E017 asked for E012's claims, the request was refused without making any AI or tool calls. I also added a 4-call limit in the agent's should_continue() function.
Module 4:I built decide_claim() in claim_rules.py to make approval decisions using Python rules, not AI. The AI only reads receipts. It checks the meal limit, 30-day deadline, and duplicate claims.
Module 5:I implemented record_decision() using a single guarded UPDATE. It only updates claims with manager_review status, so the first click wins. In my test, the first click recorded the approval, while the second returned "Decision already recorded." This ensures a decision cannot be changed by clicking another link.

4.Module 1 : In gemini_client.py, the call_gemini() function tries up to 3 times with a growing wait (1 second before the second attempt, 2 seconds before the third). If all attempts fail, it raises GeminiAPIError, and the handler converts that to "I apologize, but I'm having trouble connecting right now."

5.Module 1 : Only the user's message text and the system instruction go to Gemini. No real employee data exists yet—Module 1 uses made-up questions. The API key stays in .env and is never logged or printed
Module 3a: The claims tool gets the employee ID from _meta, which handler.py sets after verifying the employee details in employees.csv. It never takes the ID from the user's message. I tested it as E012 by asking, "What is my last claim?" and it returned only their claim, EXP-0033 worth ₹1,840. Since the tool has no employee_id input, users cannot request someone else's claims.

6.Module 2 : The handbook search uses embeddings to find the TOP_K (5) most relevant passages based on meaning. It uses a set in found_rule_ids() to quickly check valid rule IDs. Results are sorted from best to worst, with scores between 0 and 1.
Module 3b: The agent uses LangGraph with two main steps: model_step for AI responses and tool_step_node for tool calls. It checks the 4-call limit to prevent endless loops. The guard uses regex to detect employee IDs in the message in O(n) time. It runs before the AI, so requests for other employees' claims are blocked before reaching the model.
Module 4: I used a set to detect duplicate claims in O(1) time per check. Vendor names are normalized by removing extra spaces and converting them to lowercase. Meal limits are stored in data/rule_card.csv, so they can be changed without modifying the code.
Module 5: I used HMAC-SHA256 to secure approval links and prevent tampering. hmac.compare_digest() safely compares signatures to prevent timing attacks. The system checks the token format first, then the signature, and finally its expiry.

7.Module 1 : When I asked "What is FinnacleDesk?" the response showed 44 input tokens, 38 output tokens, 82 total, and took 2.48 seconds.
Module 2: When E012 asked about the meal limit, the search found 5 relevant passages, with FIN-001 scoring 0.71. The final answer used 1,890 tokens. ChromaDB handles the search locally, so only Gemini's answer generation uses AI.
Module 3a:The get_my_expense_claims tool reads directly from the CSV and returns JSON without calling AI. As E017, I retrieved EXP-0033 instantly with zero token usage.
Module 3b:The agent uses 2 AI calls per answer: one to select the tool and another to generate the final response. It used 1,182 tokens for E017's claim-status query and 1,890 tokens for E012's meal-limit query. Requests for other employees' claims are blocked by the guard before any AI call, using zero tokens.
Module 4: Filing RC-14 as E012 took 4.42 seconds and used 1,534 tokens to read the receipt. The decision step took only 0.03 seconds with 0 AI tokens because it uses Python rules. This keeps costs low and prevents misleading text on receipts from affecting approval.
Module 6: The full eval run used 16 AI calls and cost an estimated $0.0090, with a median response time of 3.73 seconds. My two new cases took 1.55 seconds and 3.31 seconds respectively. Since GitHub runs the evals in replay mode using saved responses, CI has zero Gemini API cost.

8.Module 1 : I built the call_gemini() function in Module 1. I developed FinnacleDesk module by module using Kiro, an AI-powered development environment. I worked through Requirements (defining what success means), Execution Plan (which files change), Code Generation Plan (the implementation steps), and Code and Test Run (writing code and verifying it).
Module 2 : I implemented three functions: split_into_rules() to split the handbook into 12 rules, search() to find relevant passages, and found_rule_ids() to verify valid rule IDs. The index was built successfully, and all 6 pytest tests passed.
Module 3a: I created the get_my_expense_claims() tool in finnacle_mcp_server/tools.py. It reads expenses.csv and shows claims based on the employee ID provided through _meta. I tested it with E017 and E012, and it returned only their respective claims. All 7 tests passed, and the provided files were left unchanged.
Module 3b: I built guard.py to protect employee privacy and agent.py to manage the AI and tool workflow using LangGraph. All 12 tests passed. When I asked about my last claim as E012, the agent made 2 AI calls and 1 tool call, then returned the correct status for EXP-0033. 
Module 4: I implemented decide_claim() in claim_rules.py using 118 lines of Python. I left the provided files unchanged. All 11 module tests and 43 overall tests passed. The RC-14 integration test also confirmed automatic approval under AUTO-001.
Module 5: I implemented four functions in links.py: sign(), make_token(), check_token(), and record_decision(). All 9 Module 5 tests and 59 overall tests passed. I also tested the Approve link twice and confirmed that only the first click records the decision.
Module 6: I added two eval cases to `scenarios.yaml` using the G.U.I.D.E. workflow. One tests automatic approval, and the other tests manager review for hidden instructions. All 3 module tests, 14 eval cases and 62 overall tests passed. I committed the changes after checking that no API keys were included.

