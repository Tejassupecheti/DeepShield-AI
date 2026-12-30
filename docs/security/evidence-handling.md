# Proposed evidence procedure

1. Confirm authority, purpose, owner and expiry before receipt. For suspected sexual exploitation of minors, do not request uploads, downloads or redistribution. Stop ordinary processing and use the safeguarding path in [agent safety](agent-safety.md).
2. Stream authorized bytes to private quarantine with a size cap. Compute SHA-256 at receipt. Record server UTC time separately from untrusted client timestamps. Isolate failures and prevent preview or execution.
3. After validation and preservation consent, seal the encrypted original against edits. Work on separate derivatives with their own hashes, tool versions and parent references.
4. Append each receipt, access, transfer, export and deletion to a restricted tamper-evident ledger with opaque actor, object, UTC time, purpose, authorization reference, digest and outcome. Recheck integrity before transfer. On mismatch block release and escalate.
5. Require owner confirmation of recipient and contents. Export a verified manifest and record receipt. Apply expiry and reviewed legal holds. Hashes show byte consistency only and cannot establish authenticity or admissibility.
