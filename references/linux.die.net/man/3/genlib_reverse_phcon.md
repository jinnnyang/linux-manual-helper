---
title: genlib_reverse_phcon(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_reverse_phcon"
---

# genlib_reverse_phcon(3) - Linux man page

## Name

GENLIB_REVERSE_PHCON - reverse the order of physical connectors on a bus.

## Synopsys

```
#include <genlib.h>
void GENLIB_REVERSE_PHCON(basename)
char ∗basename;
```

## Parameters

*basename*

Radical of the vector to be reversed.

## Description

**REVERSE_PHCON** will change the indexes of the vector called *basename* , making the greatest values the smallest and so on. Both hard connectors, created by **[phcon](https://linux.die.net/man/3/phcon)** (3) like functions and virtual ones, done with **[phref](https://linux.die.net/man/3/phref)** (3), will be taken into account for the reverse operation. This function is mainly useful to implement the **msb0** options of the **Alliance** CAD system module generators, as the whole design can be done with the designer choosen bit ordering, and modified on user demand only before saving.

## Example

```
#include <genlib.h>
main()
{
```

**GENLIB_DEF_PHFIG("rom");**

**/∗ Create a figure to work on ∗/**

**.**

**.**

**.**

**/∗ Reverse the bit ordering if needed ∗/**

**if (msb0)**

**GENLIB_REVERSE_PHCON("adr");**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_phcon](https://linux.die.net/man/3/genlib_phcon)** (3), **[genlib_phref](https://linux.die.net/man/3/genlib_phref)** (3), **[genlib_copy_up_con](https://linux.die.net/man/3/genlib_copy_up_con)** (3), **[genlib_copy_up_all_con](https://linux.die.net/man/3/genlib_copy_up_all_con)** (3), **[genlib_copy_up_con_face](https://linux.die.net/man/3/genlib_copy_up_con_face)** (3), **[genlib_copy_up_ref](https://linux.die.net/man/3/genlib_copy_up_ref)** (3).