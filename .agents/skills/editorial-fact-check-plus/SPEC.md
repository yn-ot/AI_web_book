# Editorial Fact Check Plus specification

[SKILL.md](SKILL.md) defines the workflow. This page defines the record and the criteria for a usable review.

## Inputs and outputs

| Input | Requirement |
| --- | --- |
| Drafts and versions | Identify the exact text. For a Git checkout, record the commit and any working-tree changes included in the review. |
| Scope and mode | Full fact-check, cross-document consistency review, or a specified batch of either. |
| Existing register | Optional for a new review. Required to preserve IDs, occurrences, and previous verdicts when resuming. |
| Output requested | Report, register update, or a revised draft when requested. |

The skill needs access to the drafts and the evidence. When external evidence is unavailable, it can still compare the text and report limited verification.

## Register fields

| Field | Requirement |
| --- | --- |
| Claim ID | Stable identifier for one independently verifiable assertion. |
| Wording and occurrences | Exact wording and all document locations. A short report may point to the full record. |
| Coverage | REVIEWED, NOT REVIEWED, or OUT OF SCOPE. Give a reason for deferral or exclusion. |
| Verdict | One verdict for each REVIEWED claim. |
| Evidence | Source and applicable edition, date, or conditions. For UNVERIFIABLE, record what was checked and what would resolve the claim. |
| Proposed wording | A correction or narrower formulation, where applicable. |
| Related IDs | Linked discrepancies and references for split or merged IDs. |

## Batch checkpoint

Record the source version, completed section boundaries, the next section, and remaining claims. Keep identified claims awaiting review separate from material awaiting inventory. Report block and cumulative totals. Count a claim once in the cumulative total even when it recurs across chapters.

## Acceptance checks

- Every reviewed claim has one verdict and evidence or a documented verification gap.
- Reviewed and deferred claims reconcile with the in-scope inventory. Verdict subtotals reconcile with reviewed claims.
- Equivalent repetitions share a single ID. Different reproductions, editions, periods, or conditions remain distinct when they affect the assertion.
- An ordinary note reading “sources consulted on 30 November” stays outside the factual count. A claim about the rules of a specified competition edition retains its edition and evidence.
- A resumed batch keeps prior IDs. Any split, merge, or changed verdict is traceable.

## License

The skill and this specification are distributed under the [MIT License](LICENSE.md), SPDX identifier `MIT`. The book and its media retain their own rights and credit statements.
