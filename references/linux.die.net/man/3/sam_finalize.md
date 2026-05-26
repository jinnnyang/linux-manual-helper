---
title: "sam_finalize(3): Terminate SAM service - Linux man page"
source: "https://linux.die.net/man/3/sam_finalize"
---

# sam_finalize(3) - Linux man page

## Name

sam_finalize - Terminate SAM service

## Synopsis

**#include <corosync/sam.h>**

**cs_error_t sam_finalize (void);**

## Description

The **sam_finalize** function is used to terminate SAM API. Once the connection is finalized, the SAM may not be used again by application. Whole functionality (health checking) will be stopped and after application fail, recovery action will not be taken.

## Return Value

This call return CS_OK value if successful, otherwise and error is returned.

## Errors

CS_ERR_BAD_HANDLE

: library was not initialized by ****sam_init** (3)** function or was finished already.

## See Also

**[sam_initialize](https://linux.die.net/man/3/sam_initialize)** (3)

## Referenced By

**[sam_overview](https://linux.die.net/man/8/sam_overview)** (8)