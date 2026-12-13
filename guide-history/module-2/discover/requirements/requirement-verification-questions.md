# Requirement Verification Questions: Module 2

## Question 1: What happens when a rule is the last one in the handbook?
When splitting the handbook, a rule's text runs from the end of its heading to the start of the next heading. The last rule (AUTO-001 in the saved handbook) has no heading after it.

**A.** Its text runs to the end of the file. *(Recommended)*  
**B.** It is excluded from the index.  
**C.** Its text includes only the paragraph directly below its heading.  
**D.** Other (please describe)

**Why A:** The rule exists and must be searchable; the natural boundary is the end of the file.

[Answer]: 

---

## Question 2: What should `search()` return when the index is empty or the question has no matches?
The collection could have no documents, or the query could fail.

**A.** Return an empty list `[]`. *(Recommended)*  
**B.** Raise an exception.  
**C.** Return a list with one "no results" placeholder dict.  
**D.** Other (please describe)

**Why A:** The handler already checks `if passages:`, so an empty list flows naturally through the existing code without breaking.

[Answer]: 

---

## Question 3: Should `found_rule_ids()` be case-sensitive when matching rule IDs in the reply?
The rule IDs in the handbook are uppercase (FIN-001, AUTO-001), but Gemini might write "fin-001" or "Fin-001".

**A.** Case-insensitive: match "FIN-001", "fin-001", "Fin-001" as the same. *(Recommended)*  
**B.** Case-sensitive: only uppercase rule IDs are matched.  
**C.** Normalize to uppercase before matching.  
**D.** Other (please describe)

**Why A:** Gemini's output format can vary, and matching by meaning (the same ID) is more robust than matching by case.

[Answer]: 

---

## Question 4: How should `found_rule_ids()` handle a rule ID that appears multiple times in the reply?
A reply might say "See FIN-001 for meals (FIN-001) and check FIN-001 again."

**A.** Return each ID only once, in the order it first appears. *(Recommended)*  
**B.** Return every occurrence, allowing duplicates.  
**C.** Return each ID in alphabetical order, ignoring the reply's order.  
**D.** Other (please describe)

**Why A:** The handler's citations list displays each rule once, so returning duplicates is unnecessary; the reply's order reflects which rule Gemini thinks is most important first.

[Answer]: 

---

## Question 5: What if Chroma returns a negative distance or a distance greater than 2?
The score formula is `1 - distance`, but cosine distance should be between 0 and 2 (vectors in opposite directions have distance 2). Numerical errors or a misconfigured index could produce unexpected values.

**A.** Clamp the score to [0, 1]: `max(0, min(1, score))`. *(Recommended)*  
**B.** Raise an error if the distance is out of range.  
**C.** Return the raw score, even if negative or above 1.  
**D.** Other (please describe)

**Why A:** The requirement says "kept between 0 and 1," so clamping handles edge cases gracefully without breaking the desk.

[Answer]: 

---

## Question 6: Should `split_into_rules()` skip rules that have a heading but no text?
A rule might have its heading (e.g., `### FIN-999 Placeholder`) but no paragraph below it.

**A.** Include it with an empty text field `""`. *(Recommended)*  
**B.** Skip it entirely.  
**C.** Raise an error.  
**D.** Other (please describe)

**Why A:** The rule exists in the handbook, so it should be in the index; embedding an empty or very short passage is valid, and the search will simply rank it low if it doesn't match the question.

[Answer]: 

---

## Assumptions
I am assuming the following based on the code and the task:

1. **The handbook format is stable:** Each rule starts with `### **RULE-ID Title**`, cleaned to `### RULE-ID Title` by `clean_markdown()`. Irregular headings or missing headings are not expected.

2. **Chroma's cosine distance is correct:** The collection is created with `{"hnsw:space": "cosine"}`, so the distances returned are cosine distances in the range [0, 2].

3. **The rule ID pattern is complete:** `RULE_ID` matches uppercase letters, a hyphen, and three digits (`[A-Z]+-\d{3}`). Rule IDs like "FIN-1" or "F-001" do not exist.

4. **The search never receives a null or empty question:** The handler checks `if not message_text.strip()` before calling the search, so `embed_question()` always receives a non-empty string.

5. **The passages list structure is known:** Each passage from `search()` must have `rule_id`, `title`, `text`, `source`, and `score` keys, as the handler accesses `p["rule_id"]` and `p["score"]`.
