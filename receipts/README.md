# Engineering receipts

Receipts are append-only evidence records. [receipt-schema.json](receipt-schema.json) provides intended fields for future authorized work. A record must separate upstream-reported observations, actual local tests, content verification, independently reviewed status and operator acceptance. An empty test array means no tests run, not passing tests. Preserve failed fixtures/later correction rather than editing claims retrospectively.

Genesis includes [source research receipt](GENESIS-RESEARCH.json), [BLACKBOX](../BLACKBOX.json), and [publication readback](PUBLICATION-READBACK.json) tied to the actual published content revision. [Local document validation](GENESIS-DOCUMENT-VALIDATION.json) records only documentation checks. A commit cannot contain its own final SHA; record exact commit readback in a subsequent receipt or external record. The current branch is not automatically accepted.
