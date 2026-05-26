---
title: pvm_tidtohost(3) - Linux man page
source: "https://linux.die.net/man/3/pvm_tidtohost"
---

# pvm_tidtohost(3) - Linux man page

## Name

pvm_tidtohost - Returns the host of the specified PVM process.

## Synopsis

```
C    int dtid = pvm_tidtohost( tid )

Fortran    call pvmftidtoh( tid, dtid )
```

## Parameters

tid
: Integer task identifier of the PVM process in question.

dtid
: Integer returns the tid of the host's pvmd3 or a negative value if an error.

## Description

The routine *pvm_tidtohost* returns the host id on which the process identified by *tid* is located.

## Errors

The following error conditions can be returned

PvmBadParam
: An invalid tid value was specified.

PvmSysErr
: pvmd not responding.

## See Also

***pvm_config** (3PVM)* , ***pvm_tasks** (3PVM)*