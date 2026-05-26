---
title: pvm_getsbuf(3) - Linux man page
source: "https://linux.die.net/man/3/pvm_getsbuf"
---

# pvm_getsbuf(3) - Linux man page

## Name

pvm_getsbuf - Returns the message buffer identifier for the active send buffer.

## Synopsis

```
C    int bufid = pvm_getsbuf( void )

Fortran    call pvmfgetsbuf( bufid )
```

## Parameters

bufid
: Integer returning message buffer identifier for the active send buffer.

## Description

The routine *pvm_getsbuf* returns the message buffer identifier *bufid* for the active send buffer or 0 if there is no current buffer.

## Examples

```
C:
    bufid = pvm_getsbuf();

Fortran:
    CALL PVMFGETSBUF( BUFID )
```

## Errors

No error conditions are returned by *pvm_getsbuf*

## See Also

***pvm_getrbuf** (3PVM)*