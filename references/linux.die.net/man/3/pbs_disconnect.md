---
title: pbs_disconnect(3) - Linux man page
source: "https://linux.die.net/man/3/pbs_disconnect"
---

# pbs_disconnect(3) - Linux man page

## Name

pbs_disconnect - disconnect from a pbs batch server

## Synopsis

#include <pbs_error.h>  
#include <pbs_ifl.h>

```
int pbs_disconnect(int connect)
```

## Description

The virtual stream connection specified by *connect* , which was established with a server by a call to **pbs_connect** (), is closed.

## See Also

**pbs_connect** (3B)

## Diagnostics

When the connection to batch server has been successfully closed, the routine will return zero. Otherwise, a non zero error is returned. The error number is also set in pbs_errno.