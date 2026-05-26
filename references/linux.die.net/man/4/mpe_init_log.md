---
title: "mpe_init_log(4): Initialize for logging - Linux man page"
source: "https://linux.die.net/man/4/mpe_init_log"
---

# mpe_init_log(4) - Linux man page

## Name

MPE_Init_log - Initialize for logging

## Synopsis

```
int MPE_Init_log()
```

## Notes

Initializes the MPE logging package. This must be called before any of the other MPE logging routines. It is collective over *MPI_COMM_WORLD*

## See Also

MPE_Finish_log

## Location

mpe_log.c