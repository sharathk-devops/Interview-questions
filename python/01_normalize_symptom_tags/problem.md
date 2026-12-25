## 1. Normalize Patient Symptom Tags

You are building the symptom-preprocessing step for a Django healthcare app.

Given a raw comma-separated string of symptoms `raw_text`:
1. Split by comma `,`.
2. For each symptom, convert to **lowercase**, remove leading/trailing whitespace, collapse multiple internal spaces to a single space, and strip punctuation except spaces/letters/digits.
3. Skip empty items.
4. Remove duplicates while **preserving the order of first appearance**.
5. Return the cleaned list (return `[]` if `raw_text` is empty, whitespace-only, or `None`).

### Sample Input & Output
```python
normalize_symptoms("  Fever!,  mild   cough, FEVER , , head-ache?  ")
# -> ["fever", "mild cough", "headache"]

normalize_symptoms("   ,,,  ")
# -> []
```
