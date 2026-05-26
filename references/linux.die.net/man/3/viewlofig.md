---
title: "viewlofig(3): elements of lofig_list - Linux man page"
source: "https://linux.die.net/man/3/viewlofig"
---

# viewlofig(3) - Linux man page

## Name

viewlofig - display elements of a **lofig_list**

## Synopsys

```
#include "mlo.h"
void viewlofig(ptfig)
lofig_list ∗ptfig;
```

## Parameter

*ptfig*

Pointer to the **lofig** to be scaned

## Description

**viewlofig** scans all the primary elements of the **lofig_list** loaded in ram, and displays a textual output of the data strcuture contents. The *LOINS* , *LOCON* , *LOSIG* and *LOTRS* are scaned, and their contents displayed.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_fig_to_file(ptfig)
lofig_list ∗ptfig;
{
FILE ∗file = freopen(ptfig->NAME, WRITE_TEXT, stdout);
```

**if (!file) {**

**(void)fputs("Can't reopen stdout!\n", stderr);**

**EXIT();**

**}**

**viewlofig(ptfig->NAME); /∗ to file called name ∗/**

**(void)fclose(file);**

**}**

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewloins](https://linux.die.net/man/3/viewloins)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).

## Referenced By

**[viewlocap](https://linux.die.net/man/3/viewlocap)** (3), **[viewlores](https://linux.die.net/man/3/viewlores)** (3), **[viewloself](https://linux.die.net/man/3/viewloself)** (3)