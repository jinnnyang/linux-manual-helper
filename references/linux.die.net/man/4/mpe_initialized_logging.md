---
title: mpe_initialized_logging(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_initialized_logging"
---

# mpe_initialized_logging(4) - Linux man page

## Name

MPE_Initialized_logging - Indicate whether MPE_Init_log or MPE_Finish_log have been called.

## Synopsis

```
int MPE_Initialized_logging ()
```

## Returns

0 if MPE_Init_log has not been called, 1 if MPE_Init_log has been called but MPE_Finish_log has not been called, and 2 otherwise.

## Location

mpe_log.c