# Validation

Minimal checks used for this marketplace submission:

```bash
python3 -m compileall langchain_agent_near_job_worker tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

Publishing checklist:

```bash
python3 -m build
twine upload dist/*
```
