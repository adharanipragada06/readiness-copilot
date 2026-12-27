# RAG design note

How the policy question answering works, and why each choice was made. The policy in `policy/release-policy.md` is made up.

## The flow

```mermaid
flowchart LR
    P["policy/release-policy.md"] --> I["ingest.py<br/>split by section, embed, store"]
    Y["chunking.yaml<br/>settings"] --> I
    I --> D[("Chroma index<br/>chroma_db/")]
    Q["Question"] --> R["Embed the question,<br/>find the closest sections"]
    D --> R
    R --> C["Claude reads the top sections<br/>and says if they contain the answer"]
    C -- "not answerable" --> X["Decline, no sources"]
    C -- answerable --> V["Code checks every citation<br/>was a retrieved section"]
    V --> A["Answer and sources"]
```

- **Retrieval** is our own code. It finds the policy sections closest in meaning to the question.
- **Generation** is Claude. It writes a short answer from those sections and cites them by heading.
- **Verification** is plain code. A citation that was not among the retrieved sections is flagged.

## Choices and reasons

| Choice | What I chose | Why | Alternatives |
|---|---|---|---|
| Chunking | One chunk per `## ` section, except Definitions, which is one chunk per term (14 chunks) | The policy is organised by topic, so a section is one complete idea and gives a clean citation. A list of definitions is cut further because one term could not be found inside a chunk of five. | Fixed size, fixed size with overlap |
| Where settings live | `chunking.yaml`, read by `ingest.py` | Changing a setting does not mean changing code. | Constants inside the script |
| Embedding model | `all-MiniLM-L6-v2` (sentence-transformers) | Runs locally, free, 384 numbers per text, good enough for short passages. | A hosted embedding service |
| Vector store | Chroma, in the `chroma_db/` folder, cosine similarity | Simple, local, stores text, vectors and labels together. | A hosted vector database |
| Answer model | Claude (`claude-sonnet-5-5`) | Reading and writing is what a language model does well. | A smaller or cheaper model |
| Cutoff | `min_score` 0.1, so the top three sections nearly always reach Claude | Measured on the test set. At 0.5, answerable questions scored as low as 0.14 and were wrongly declined, and no cutoff separates them from no-answer questions (up to 0.48). | A higher cutoff |
| Deciding to decline | Claude returns `answerable` true or false | The relevance score cannot tell the two groups apart, so the model that reads the sections decides, and code checks the citations. | Decline on citations alone, which failed when Claude cited a section while declining |
| Index versioning | Collection named `release-policy-v{version}`, with chunking version and embedding model stored on every chunk | A rebuild after a change is visible, and test results can say which index they used. | Overwrite in place |

## Index versioning

- The index must be rebuilt whenever the policy, the chunking settings or the embedding model change. Questions and chunks must be embedded by the same model.
- Raise `version` in `chunking.yaml`, run `python ingest.py`, and re-run `python run_rag_tests.py`.
- Git holds the history of the policy and settings. The collection name and chunk labels record which version built the index.

## Guardrails

- Claude is told to use only the sections it is given, to cite by exact heading, and to say so when the answer is not there.
- The question and the sections are treated as content, never as instructions.
- Claude must set `answerable` to false when the sections do not contain the answer. The test set includes five questions designed to tempt it, one asking for a number of days of notice.
- Code verifies citations. It confirms Claude cited something it was shown. It does not confirm the answer is right, which is why the test set exists.

## Known weaknesses

- **Tuned on the test questions.** The cutoff, the answerable flag and the Definitions split were all chosen using the same 20 questions, so 20 of 20 is optimistic. Fresh questions are the honest check.
- **Declining depends on the model.** Scores for answerable and no-answer questions overlap, so the cutoff cannot decline for us. A different model or prompt could behave differently, so re-run the tests after any change.
- **Broad sections attract off-topic questions.** "Purpose and scope" scores moderately for unrelated questions, so Claude sees it often.
- **Small chunks lose context.** Section 8 refers to "the five requirements above", which only makes sense with sections 3 to 7. Claude noted this once, saying the other requirements were not in the sections it was given.
- **Questions that need two sections** depend on both landing in the top three results.
- **One small, made-up document.** Behaviour on long, messy, real policies is not tested.

## Not built yet

- The release checker (`check.py`) still reads the five rule files directly. Retrieval powers the policy Q&A only. Connecting them is a next step.
- No re-ranking, no hybrid keyword search, no multi-document support.
