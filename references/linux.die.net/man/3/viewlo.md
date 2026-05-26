---
title: viewlo(3) - Linux man page
source: "https://linux.die.net/man/3/viewlo"
---

# viewlo(3) - Linux man page

## Name

viewlo - scan all **lofig_list** s and display their elements

## Synopsys

```
#include "mlo.h"
void viewlo();
```

## Description

**viewlo** scans all the elements of the entire **lofig_list** loaded in ram, and displays a textual output of the data strcuture contents. All the figures are treated, the first one beeing pointed to by **HEAD_LOFIG** , the global variable that points to the head of all **lofig** s.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_all_to_file(name)
char ∗name;
{
FILE ∗file = freopen(name, WRITE_TEXT, stdout);
```

**if (!file) {**

**(void)fputs("Can't reopen stdout!\n", stderr);**

**EXIT();**

**}**

**viewlo(); /∗ to file called name ∗/**

**(void)fclose(file);**

**}**

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **[viewloins](https://linux.die.net/man/3/viewloins)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).

## Referenced By

**[viewlocap](https://linux.die.net/man/3/viewlocap)** (3), **[viewlores](https://linux.die.net/man/3/viewlores)** (3), **[viewloself](https://linux.die.net/man/3/viewloself)** (3)