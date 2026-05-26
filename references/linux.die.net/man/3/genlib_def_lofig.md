---
title: genlib_def_lofig(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_def_lofig"
---

# genlib_def_lofig(3) - Linux man page

## Name

GENLIB_DEF_LOFIG - open a netlist model as current figure

## Synopsys

```
#include <genlib.h>
void GENLIB_DEF_LOFIG(cellname)
char ∗cellname;
```

## Parameters

*cellname*

Name of the cell which all futher calls to genlib logical functions will work on

## Description

**DEF_LOFIG** defines the current working structural figure by it's name, the *cellname* argument. It can be use anywhere in the **genlib** program, but must appear at least once at the top of it, since it also initalize the user's preferences through environment variables.  
If the figure called cellname doesn't exists in memory, it is created. If it already exists in memory, it makes it the current working figure. **DEF_LOFIG** doesn't look on disk for the figure *cellname* , so be careful not to overwrite an existing file while saving later on.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_LOFIG("cell");**

**/∗ Place an instance ∗/**

**GENLIB_LOINS("model","instance", "sig1", "sig2", "sig3", "vdd", "vss", EOL);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_LOFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_save_lofig](https://linux.die.net/man/3/genlib_save_lofig)** (3).

## Referenced By

**[genlib_load_lofig](https://linux.die.net/man/3/genlib_load_lofig)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3), **[genlib_loinse](https://linux.die.net/man/3/genlib_loinse)** (3), **[genlib_set_locap](https://linux.die.net/man/3/genlib_set_locap)** (3), **[genlib_set_lores](https://linux.die.net/man/3/genlib_set_lores)** (3), **[genlib_set_loself](https://linux.die.net/man/3/genlib_set_loself)** (3)