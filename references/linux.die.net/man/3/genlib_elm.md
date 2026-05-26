---
title: genlib_elm(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_elm"
---

# genlib_elm(3) - Linux man page

## Name

GENLIB_ELM - Creates a single element bus name for netlist

## Synopsys

```
#include <genlib.h>
char ∗GENLIB_ELM(busname, index);
char ∗busname;
long index;
```

## Parameters

*busname*

Common signal name for a bus

*index*

Index of the demanded signal belonging to the bus

## Description

*ELM* Creates a single element bus names valid for the genlib netlist functions that manipulate the signal, and/or connector, concept. They are:

: **[loins](https://linux.die.net/man/3/loins)** (3) **  
  LOCON** (3)

The *index* argument gives the index of the name to be created.  
This function has a constant equivalent, it means that if the *index* value is known at compilation time, one should better use, for readability purposes, the "[n]" construct.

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

**GENLIB_LOCON(GENLIB_BUS("i", b, e), INPUT, BUS("sig", b, e);**

**GENLIB_LOCON("o[2:0]", OUTPUT, "sigout[4:6]");**

**/∗ Place an instance ∗/**

**GENLIB_LOINS("model","instance", GENLIB_ELM("sig", e/2), "sigout[6]", EOL);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_LOFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_bus](https://linux.die.net/man/3/genlib_bus)** (3).

## Referenced By

**[genlib_locap](https://linux.die.net/man/3/genlib_locap)** (3), **[genlib_locon](https://linux.die.net/man/3/genlib_locon)** (3), **[genlib_lores](https://linux.die.net/man/3/genlib_lores)** (3), **[genlib_loself](https://linux.die.net/man/3/genlib_loself)** (3), **[genlib_losig](https://linux.die.net/man/3/genlib_losig)** (3), **[genlib_lotrs](https://linux.die.net/man/3/genlib_lotrs)** (3)