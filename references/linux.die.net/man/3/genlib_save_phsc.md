---
title: "genlib_save_phsc(3): save layout on disk - Linux man page"
source: "https://linux.die.net/man/3/genlib_save_phsc"
---

# genlib_save_phsc(3) - Linux man page

## Name

GENLIB_SAVE_PHSC - save a layout on disk

## Synopsys

```
#include <genlib.h>
void GENLIB_SAVE_PHSC();
```

## Description

**SAVE_PHSC** saves the current working figure previously definded by a **DEF_PHFIG** or **DEF_PHSC** call, and performs a **DEF_AB(0L, 0L, 0L, 0L)** just before saving the figure, in order to give it the appropriate size for standard cell blocks. **SAVE_PHSC** uses environment variables to choose the file format and the path to the file.  
No check is made to see if a file with the same name already exists on disk, so be careful not to overwrite some precious data.

## Error

**"GENLIB_SAVE_PHSC impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** or **DEF_PHSC. So it isn't possible to save anything. you must call DEF_PHFIG before any other layout action.**

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a physical figure to work on ∗/**

**GENLIB_DEF_PHSC("cell");**

**/∗ Place an instance ∗/**

**GENLIB_SC_PLACE("finst", NOSYM,0L,0L);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHSC();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phsc](https://linux.die.net/man/3/genlib_def_phsc)** (3), **[mbk_out_ph](https://linux.die.net/man/1/mbk_out_ph)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1).

## Referenced By

**[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3), **[genlib_sc_place](https://linux.die.net/man/3/genlib_sc_place)** (3), **[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3)