---
title: "dpm_delreplica(3): delete given replica - Linux man page"
source: "https://linux.die.net/man/3/dpm_delreplica"
---

# dpm_delreplica(3) - Linux man page

## Name

dpm_delreplica - delete a given replica

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include "dpm_api.h"**

**int dpm_delreplica (char *** *pfn* **)**

## Description

**dpm_delreplica** deletes a given replica. It removes the file from disk, updates the pool free space and removes the replica entry from the DPNS.

*pfn*
: is the Physical File Name for the replica.

## Return Value

This routine returns 0 if the operation was successful or -1 if the operation failed. In the latter case, **serrno** is set appropriately.

## Errors

**ENOENT**
: The named file or replica does not exist.

**EACCES**
: Search permission is denied on a component of the parent directory or the effective user ID does not match the owner of the file or write permission on the file entry itself is denied.

**EFAULT**
: *pfn* is a NULL pointer.

**ENAMETOOLONG**
: The length of *pfn* exceeds **CA_MAXSFNLEN** .

**SENOSHOST**
: Host unknown.

**SENOSSERV**
: Service unknown.

**SECOMERR**
: Communication error.

## See Also

*****[castor_limits](https://linux.die.net/man/4/castor_limits)** (4)*** , *****[dpns_addreplica](https://linux.die.net/man/3/dpns_addreplica)** (3)*** , *****[dpns_listreplica](https://linux.die.net/man/3/dpns_listreplica)** (3)***