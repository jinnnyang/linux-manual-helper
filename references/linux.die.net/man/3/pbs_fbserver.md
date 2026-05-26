---
title: "pbs_fbserver(3): pbs fall-back server name - Linux man page"
source: "https://linux.die.net/man/3/pbs_fbserver"
---

# pbs_fbserver(3) - Linux man page

## Name

pbs_fbserver - get the pbs fall-back server name

## Synopsis

#include <pbs_error.h>  
#include <pbs_ifl.h>

```
int pbs_fbserver()
```

## Description

A character string is returned containing the name of the fall-back PBS server. The fall-back server is the second server listed when configured to run in high-availability mode.

## See Also

**qsub** (1B), **pbs_connect** (3B), **pbs_default** (3B), **pbs_fbserver** (3B), **pbs_disconnect** (3B), and the PBS External Reference Specification

## Diagnostics

If the fall-back server cannot be determined, a NULL value is returned.