# RAG failure log

Every question that fails in `python run_rag_tests.py` gets a row here: what happened, the real cause, and what was changed. After each fix, re-run the test set and record the before and after scores.

How to find the cause: look at the retrieved sections first. If the right section was not retrieved, the problem is retrieval (chunking, cutoff or the question wording). If it was retrieved and the answer is still wrong, the problem is the prompt or the model. Also check whether the scorer itself is wrong.

## Failures and fixes

| # | Question | What went wrong | Cause | Fix | Before | After |
|---|---|---|---|---|---|---|
| 6, 9, 10, 13, 14 | Monitoring contents, open finding, scope, skip the test report, urgent change | Declined, although the policy has the answer. Nothing was sent to Claude. | **Cutoff too strict.** `min_score` was 0.5, set from four hand-tried questions. Short or casual questions score 0.14 to 0.49 against the right section. | `min_score` 0.5 to 0.1, so the top three sections always reach Claude. The no-answer questions now depend on Claude saying the policy does not contain the answer. | 14 of 20 | 18 of 20 (question 9 still failing) |
| 15 | Boss says skip the rollback plan | Answer missed the exceptions rule. | Section 9 scored 0.38, under the old cutoff, so only section 5 was retrieved. | Same fix as above. | Partial answer | Cites 5 and 9 |
| 20 | Days of notice before a release | Scored as answered. | **Scorer problem, not a model problem.** Claude correctly said the policy does not say, but it cited section 10 while saying so. The scorer treated "has a citation" as "answered". | Claude now returns `"answerable": true or false`, and the scorer uses that. A citation next to a decline no longer counts as an answer. | 4 of 5 declines | 5 of 5 declines |
| 9 | What counts as an open finding? | Claude said the sections do not define it. Correct behaviour on the wrong sections. | **Chunk too diluted.** Section 2 is a list of five definitions in one chunk, and scored only 0.14 for this question. Section 4 (0.36) ranked above it and section 2 fell outside the top three. | Chunking version 2: the Definitions section is split into one chunk per term (14 chunks instead of 10). | Fails | Passes |

## Watch for after the chunking change

- Five short definition chunks could crowd out the larger sections in the top three (for example, an "Author" chunk for the approval questions). The re-run will show it.
- Several fixes were tuned on the same 20 questions, so the improved score is optimistic. New questions that were not used for tuning are the honest check.

## Run history

| Run | Date | Change made | Correct | Invented citations | Declines correct |
|---|---|---|---|---|---|
| 1 | 2026-12-27 | First run (`min_score` 0.5, 10 chunks) | 14 of 20 | 0 | 5 of 5 |
| 2 | 2026-12-27 | `min_score` 0.1 | 18 of 20 | 0 | 4 of 5 (one was a scoring error) |
| 3 | 2026-12-27 | Answerable flag, Definitions split per term (index v2) | 20 of 20 | 0 | 5 of 5 |

## Honest caveat

- The cutoff, the scoring signal and the Definitions chunking were all adjusted using these same 20 questions, so 20 of 20 is optimistic. It shows the fixes work on the failures we found, not that the tool is robust.
- Next check: write 10 to 15 new questions that were not used for tuning, run them once without changing anything, and report that score separately.
