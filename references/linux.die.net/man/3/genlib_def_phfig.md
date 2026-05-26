---
title: genlib_def_phfig(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_def_phfig"
---

# genlib_def_phfig(3) - Linux man page

## Name

GENLIB_DEF_PHFIG - open a layout model as current figure

## Synopsys

```
#include <genlib.h>
void GENLIB_DEF_PHFIG(cellname)
char ∗cellname;
```

## Parameters

*cellname*

Name of the cell which all futher calls to genlib physical functions will work on

## Description

**DEF_PHFIG** defines the current physical working figure by it's name, the *cellname* argument. It can be use anywhere in the **genlib** program, but must appear at least once at the top of it, since it also initalize the user's preferences through environment variables.  
If the figure called cellname doesn't exists in memory, it is created. If it already exists in memory, it makes it the current working figure. **DEF_PHFIG** doesn't look on disk for the figure *cellname* , so be careful not to overwrite an existing file while saving later on.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("mycell");**

**/∗ Place an instance ∗/**

**GENLIB_PLACE("mymodel","firstinstance", NOSYM,0L,0L);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phsc](https://linux.die.net/man/3/genlib_def_phsc)** (3).

## Referenced By

**[genlib_copy_up_all_con](https://linux.die.net/man/3/genlib_copy_up_all_con)** (3), **[genlib_copy_up_all_ref](https://linux.die.net/man/3/genlib_copy_up_all_ref)** (3), **[genlib_copy_up_con](https://linux.die.net/man/3/genlib_copy_up_con)** (3), **[genlib_copy_up_con_face](https://linux.die.net/man/3/genlib_copy_up_con_face)** (3), **[genlib_copy_up_ref](https://linux.die.net/man/3/genlib_copy_up_ref)** (3), **[genlib_copy_up_seg](https://linux.die.net/man/3/genlib_copy_up_seg)** (3), **[genlib_get_con_x](https://linux.die.net/man/3/genlib_get_con_x)** (3), **[genlib_get_con_y](https://linux.die.net/man/3/genlib_get_con_y)** (3), **[genlib_get_ins_x](https://linux.die.net/man/3/genlib_get_ins_x)** (3), **[genlib_get_ins_y](https://linux.die.net/man/3/genlib_get_ins_y)** (3), **[genlib_get_ref_x](https://linux.die.net/man/3/genlib_get_ref_x)** (3), **[genlib_get_ref_y](https://linux.die.net/man/3/genlib_get_ref_y)** (3), **[genlib_load_phfig](https://linux.die.net/man/3/genlib_load_phfig)** (3), **[genlib_phcon](https://linux.die.net/man/3/genlib_phcon)** (3), **[genlib_phref](https://linux.die.net/man/3/genlib_phref)** (3), **[genlib_phseg](https://linux.die.net/man/3/genlib_phseg)** (3), **[genlib_phvia](https://linux.die.net/man/3/genlib_phvia)** (3), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_place_con_ref](https://linux.die.net/man/3/genlib_place_con_ref)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_on](https://linux.die.net/man/3/genlib_place_on)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_seg_ref](https://linux.die.net/man/3/genlib_place_seg_ref)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[genlib_place_via_ref](https://linux.die.net/man/3/genlib_place_via_ref)** (3), **[genlib_wire1](https://linux.die.net/man/3/genlib_wire1)** (3), **[genlib_wire2](https://linux.die.net/man/3/genlib_wire2)** (3), **[genlib_wire3](https://linux.die.net/man/3/genlib_wire3)** (3)