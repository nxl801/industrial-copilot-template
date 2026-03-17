# Testcase Deduplication Rules

Use these rules after parallel testcase generation.

## Merge only when all are materially equivalent
- same requirement intent
- same primary objective
- same preconditions or equivalent starting state
- same expected result
- same risk significance

## Prefer keeping the testcase that has
1. clearer traceability
2. more explicit observability
3. more precise failure expectation
4. better evidence requirements

## Do not merge if any of these differ materially
- one case is positive and another is negative
- one case is boundary-focused and the other is nominal
- one case is recovery-focused and the other is not
- one case requires real hardware and the other does not
- one case is safety-sensitive and the other is not
- one case validates audit/logging while the other does not

## Required audit record
For every removed duplicate, record:
- removed testcase id
- kept testcase id
- reason for merge
