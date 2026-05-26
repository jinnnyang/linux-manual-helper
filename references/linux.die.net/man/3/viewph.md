---
title: "viewph(3): all phfig_lists/their elements - Linux man page"
source: "https://linux.die.net/man/3/viewph"
---

# viewph(3) - Linux man page

## Name

viewph - display all the **phfig_list** s and their elements

## Synopsys

```
#include "mph.h"
void viewph();
```

## Description

**viewph** scans all the elements of the entire **phfig_list** loaded in ram, and displays a textual output of the data strcuture contents. All the figures are treated, the first one beeing pointed to by **HEAD_PHFIG** , the global variable that points to the head of all **phfig** s.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mph.h"
void view_all_to_file(name)
char ∗name;
{
FILE ∗file = freopen(name, WRITE_TEXT, stdout);
```

**if (!file) {**

**(void)fputs("Can't reopen stdout!\n", stderr);**

**EXIT();**

**}**

**viewph(); /∗ to file called name ∗/**

**(void)fclose(file);**

**}**

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **view_phfig** (3), **view_phins** (3), **view_phseg** (3), **view_phref** (3), **view_phvia** (3), **view_phfigcon** (3).

## Referenced By

**[viewphcon](https://linux.die.net/man/3/viewphcon)** (3), **[viewphins](https://linux.die.net/man/3/viewphins)** (3), **[viewphref](https://linux.die.net/man/3/viewphref)** (3), **[viewphseg](https://linux.die.net/man/3/viewphseg)** (3)