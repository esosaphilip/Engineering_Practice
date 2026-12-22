 with `level=logging.ERROR`, the `WARNING` lines disappeared, and your code didn't change. That's the power of the filter.

**Half of your sentence is right:**
- `ERROR` → `logger.info` is **hidden** ✅
- `DEBUG` → `logger.info` is **shown** ❌ (you said hidden)

The filter shows **its own level and everything above it**:

```text
DEBUG < INFO < WARNING < ERROR

level=DEBUG   → shows DEBUG, INFO, WARNING, ERROR   (everything)
level=INFO    → shows        INFO, WARNING, ERROR
level=WARNING → shows              WARNING, ERROR
level=ERROR   → shows                       ERROR
```

So `DEBUG` is the **most** talkative setting, the one you use while hunting a bug. `ERROR` is the quietest.

**Commit it with the daily loop:** `pytest` → `git diff` → add → commit, with a message like `Replace print with logging in invoice processing` → push.

**Next topic: configuration.** The VAT rate (`19`) and later API keys shouldn't be written into the code. Say when you're ready.