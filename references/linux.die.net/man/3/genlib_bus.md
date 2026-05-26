---
title: "genlib_bus(3): Creates bus name for netlist - Linux man page"
source: "https://linux.die.net/man/3/genlib_bus"
---

# genlib_bus(3) - Linux man page

## Name

GENLIB_BUS - Creates a bus name for netlist

## Synopsys

```
#include <genlib.h>
char ∗GENLIB_BUS(busname, from, to);
char ∗busname;
long from, to;
```

## Parameters

*busname*

Common signal name for a bus

*from*

Starting index of the set of signal, *from* included

*to*

Ending index of the set of signal, *to* included

## Description

*GENLIB_BUS* Creates a set of names, based upon a common name, valid for the genlib netlist functions that manipulate the signal, and/or connector, concept. They are:

: **[loins](https://linux.die.net/man/3/loins)** (3) **  
  LOCON** (3)

The *from, to* arguments give the boundaries of the bus to be created, both of them beeing included in the set. The function allows increasing or decreasing order busses, as one could expect.  
This function has a constant equivalent, it means that if the *from, to* values are known at compilation time, one should better use, for readability purposes, the "[n:m]" construct.

## Example

```
#include <genlib.h>
main()
{
int b = 0;
int e = 12;
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_LOFIG("mycell");**

**/∗ define interface ∗/**

**GENLIB_LOCON(GENLIB_BUS("i", b, e), INPUT, GENLIB_BUS("sig", b, e);**

**GENLIB_LOCON("o[2:0]", OUTPUT, "sigout[4:6]");**

**/∗ Place an instance ∗/**

**GENLIB_LOINS("model","instance", GENLIB_BUS("sig", e/2), "sigout[6]", EOL);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_LOFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_elm](https://linux.die.net/man/3/genlib_elm)** (3).

## Referenced By

**[genlib_locap](https://linux.die.net/man/3/genlib_locap)** (3), **[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3), **[genlib_lores](https://linux.die.net/man/3/genlib_lores)** (3), **[genlib_loself](https://linux.die.net/man/3/genlib_loself)** (3), **[genlib_losig](https://linux.die.net/man/3/genlib_losig)** (3), **[genlib_lotrs](https://linux.die.net/man/3/genlib_lotrs)** (3)