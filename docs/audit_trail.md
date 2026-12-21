## Collected Data
<!-- List each field present in logs/audit.jsonl.
     For each field, explain why it is necessary
     and why the raw input is not retained. -->

- `request_id`: Correlates a single request across logs and traces without retaining payload contents.
- `model_version`: Identifies the served model artifact for drift and regression debugging.
- `git_sha`: Links the running container to its exact source commit.
- `mlflow_run_id`: Connects predictions to training parameters, metrics, and dataset lineage.
- `prediction`: Records the output label for monitoring and auditing.
- `confidence`: Tracks model certainty to detect edge cases or distribution shifts.
- `latency_ms`: Measures request timing to catch bottlenecks or timeouts.
- `user_id_pseudo`: Groups requests per caller for abuse/rate checks without exposing raw user IDs.

## Legal Basis (GDPR)
<!-- What legal basis justifies the collection of these logs?
     Reference the applicable GDPR articles (6.1.f or 6.1.c).
     If the AI Act imposes this logging, specify the relevant article. -->
- **GDPR Art. 6(1)(f) (Legitimate interests):** Primary basis for operational auditing, security, and reliability (subject to a balancing test).
- **GDPR Art. 6(1)(c) (Legal obligation):** Applies only if a separate statute mandates log retention.
- **EU AI Act:** Arts. 12, 19, and 26(6) set logging/retention expectations for **high-risk** AI systems; for a low-risk Iris demo API, this is voluntary governance.

## Retention Period
<!-- What minimum duration does the AI Act impose?  
     What duration have you chosen for this project, and why? -->

- **Project choice:** **30–90 days** for a local/educational prototype (or **6 months** to mirror high-risk governance), minimizing exposure window.

## Data Protection
<!-- How are user_ids protected?
     Explain the difference between pseudonymization and anonymization
     and justify the choice made here. -->

- `user_id_pseudo` should use keyed/salted hashing (e.g., HMAC-SHA256 with a secret pepper) or a separate token mapping—never raw IDs or un-salted hashes.
- **Pseudonymization (GDPR Art. 4(5))** remains reversible with extra secrets and is still personal data; **anonymization** is irreversible and outside GDPR scope.

## User Rights
<!-- How can a user exercise their right of access, rectification, or deletion on their logs? -->

- **Access (Art. 15):** Resolve the caller's ID via the protected mapping/key to return only their matching records.
- **Rectification (Art. 16):** Keep historical runtime logs immutable; append a correction/annotation note instead of rewriting past outputs.
- **Erasure (Art. 17):** Rotate/destroy per-user mapping keys where allowed, rewrite/purge matching entries into a rotated log segment, and document any statutory retention exceptions.