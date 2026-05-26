---
title: lfc_listrep4gc(3) - Linux man page
source: "https://linux.die.net/man/3/lfc_listrep4gc"
---

# lfc_listrep4gc(3) - Linux man page

## Name

lfc_listrep4gc - list replica entries that can be garbage collected

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "lfc_api.h"**

**struct lfc_filereplicax *lfc_listrep4gc (const char *** *poolname* **, int** *flags* **, lfc_list *** *listp* **)**

## Description

**lfc_listrep4gc** lists replica entries that can be garbage collected.

*poolname*
: specifies the disk pool.

*flags*
: may be one of the following constant:

**CNS_LIST_BEGIN**
: the first call must have this flag set to allocate buffers and initialize pointers.

**CNS_LIST_CONTINUE**
: all the following calls must have this flag set.

**CNS_LIST_END**
: final call to terminate the list and free resources.

## Return Value

This routine returns a pointer to a structure containing the current replica entry if the operation was successful or NULL if all entries have been returned or if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOMEM**
: Memory could not be allocated for the output buffer.

**EFAULT**
: *poolname* or *listp* is a NULL pointer.

**EINVAL**
: The length of *poolname* exceeds **CA_MAXPOOLNAMELEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

**ENSNACT**
: Name server is not running or is being shutdown.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[lfc_addreplicax](https://linux.die.net/man/3/lfc_addreplicax)** (3)***