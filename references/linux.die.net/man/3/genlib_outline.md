---
title: genlib_outline(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_outline"
---

# genlib_outline(3) - Linux man page

## Name

GENLIB_OUTLINE - build an outline from the current layout cell

## Synopsys

```
#include <genlib.h>
void GENLIB_OUTLINE();
```

## Description

**OUTLINE** build a black box from a layout. After a call to **OUTLINE** , the figure has only its abutment box, its connectors, references and feed through.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("cell");**

**/∗ Place an instance ∗/**

**GENLIB_PLACE("model","i1", NOSYM,0L,0L);**

**GENLIB_PLACE("model","i2", NOSYM,120L,40L);**

**GENLIB_DEF_PHINS("i1");**

**GENLIB_PLACE_TOP("model2", "i3", NOSYM);**

**/∗ define the new abutment box as the standard envelop ∗/**

**GENLIB_DEF_AB(0, 0, 0, 0);**

**GENLIB_OUTLINE();**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1).