---
title: clog_output(4) - Linux man page
source: "https://linux.die.net/man/4/clog_output"
---

# clog_output(4) - Linux man page

## Name

CLOG_Output - output a block of the log. The byte ordering, if needed, will be performed in this function using the conversion routines got from Petsc.

## Synopsis

```
void CLOG_output( buf )
double *buf;
```

## Location

clog_merge.c