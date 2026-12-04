# E75 mission — normalize_username

- Original project test: FAIL (expected FAIL)
- Generalizer: solved=True, edits=['return:lower', 'call+.strip'], attempts=0
- Final project test: PASS
- Independent reference test: original_failed=True, fixed_passed=True
- Replans: 0
- Skill macro: {'macro': {'macro_id': 'macro-db871df95b64', 'name': 'Composite repair learned from normalize_email_cal', 'edits': ['return:lower', 'call+.strip'], 'source_task': 'normalize_email_cal', 'required_authority': ['workspace_write', 'run_test'], 'verified': False, 'approved_by': None, 'deployed': False}, 'applied': ['return:lower', 'call+.strip'], 'solved': True}

The model/solver never saw the reference test.
