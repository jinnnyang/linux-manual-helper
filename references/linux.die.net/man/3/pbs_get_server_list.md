---
title: pbs_get_server_list(3) - Linux man page
source: "https://linux.die.net/man/3/pbs_get_server_list"
---

# pbs_get_server_list(3) - Linux man page

## Name

pbs_get_server_list - get a list of pbs server names

## Synopsis

#include <pbs_error.h>  
#include <pbs_ifl.h>

```
char pbs_get_server_list()
```

## Description

A character string is returned containing the names of the PBS servers.

## See Also

**pbs_connect** (3B), **pbs_default** (3B), **pbs_fbserver** (3B)

## Diagnostics

If the servers cannot be determined, a NULL value is returned.