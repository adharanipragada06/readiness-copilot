# Decision rule

A release is **READY** only if all five rules (R1 to R5) pass.

If any rule fails, the release is **NOT READY**, and the report lists each failed rule with the reason.

This decision is made by plain code from the findings, not by the AI. The AI reads the submission and reports what it finds for each rule. A person makes the final call on whether to ship.
