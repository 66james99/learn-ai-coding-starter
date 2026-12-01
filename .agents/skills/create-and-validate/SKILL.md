---
name: create-and-validate
description: Add an example and exact-output test for a SlopLang feature, then run all of Sloperator's validation checks
---

# Create and validate

First load the `create-test-program` skill and follow it in full to add the example and its exact-output test. Do not restate or shortcut its steps here; that skill is the source of truth for the file layout, SlopLang syntax, test harness, and expected-output rules.

Once the example and test are in place, load the `validate` skill and follow it in full to run and summarize every check. That skill is the source of truth for which commands to run and how to report results.

If validation fails, report the failures before proposing fixes.
