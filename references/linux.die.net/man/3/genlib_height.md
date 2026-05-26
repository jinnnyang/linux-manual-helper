---
title: "genlib_height(3): compute height of model - Linux man page"
source: "https://linux.die.net/man/3/genlib_height"
---

# genlib_height(3) - Linux man page

## Name

GENLIB_HEIGHT - compute the height of a model

## Synopsys

```
#include <genlib.h>
long GENLIB_HEIGHT(cellname)
char ∗cellname;
```

## Parameters

*cellname*

Name of the cell which height is needed

## Description

**HEIGHT** looks for the figure called *cellname* on memory, and then on disk. When found, the figure *abutment box* height is calculated, and returned.

## Return Value

*HEIGHT* returns a long int beeing the cell *abutment box* height.

## Example

```
#include <genlib.h>
long cellHeight;
main()
{
```

**cellHeight = GENLIB_HEIGHT("mycell");**

**GENLIB_DEF_PHFIG("grumf_z");**

**GENLIB_PLACE("na2_y","ins1", NOSYM, 3 * cellHeight, 0L);**

**/∗ Save all that on disk ∗/**

**GENLIB_DEF_AB(0L, 0L, 0L, 0L);**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **GENLIB_WIDTH** (3).