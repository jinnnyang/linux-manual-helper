---
title: "signal(3): Convert signal codes - Linux man page"
source: "https://linux.die.net/man/3/signal"
---

# signal(3) - Linux man page

## Name

Tcl_SignalId, Tcl_SignalMsg - Convert signal codes

## Synopsis

```
#include <tcl.h>

 CONST char *
 Tcl_SignalId ( sig )

CONST char *
 Tcl_SignalMsg ( sig )
```

## Arguments

int *sig* (in)

A POSIX signal number such as **SIGPIPE** .

_________________________________________________________________

## Description

**Tcl_SignalId** and **Tcl_SignalMsg** return a string representation of the provided signal number ( *sig* ). **Tcl_SignalId** returns a machine-readable textual identifier such as "SIGPIPE". **Tcl_SignalMsg** returns a human-readable string such as "bus error". The strings returned by these functions are statically allocated and the caller must not free or modify them.

## Keywords

signals, signal numbers

## Referenced By

**[el_init](https://linux.die.net/man/3/el_init)** (3), **[expect](https://linux.die.net/man/1/expect)** (1), **[ksh](https://linux.die.net/man/1/ksh)** (1), **[lam_ksignal](https://linux.die.net/man/2/lam_ksignal)** (2), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[nhfsstone](https://linux.die.net/man/8/nhfsstone)** (8), **[perlipc](https://linux.die.net/man/1/perlipc)** (1), **[sam_overview](https://linux.die.net/man/8/sam_overview)** (8), **[swatch](https://linux.die.net/man/1/swatch)** (1), **[tkill](https://linux.die.net/man/1/tkill)** (1)