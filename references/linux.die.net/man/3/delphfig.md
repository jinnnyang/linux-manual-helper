---
title: "delphfig(3): delete/free physical figure - Linux man page"
source: "https://linux.die.net/man/3/delphfig"
---

# delphfig(3) - Linux man page

## Name

delphfig - delete and free a physical figure

## Synopsys

```
#include "mph.h"
int delphfig(figname)
char ∗figname;
```

## Parameter

*figname*

Name of the figure to be deleted

## Description

**delphfig** deletes the figure called *figname* from the list of physical figure in memory. All the lists of elements belonging to the figure are also deleted and freed.

## Return Value

**delphfig** returns **1** if the figure was delete, and **0** if no figure called *figname* was present in memory.

## Example

```
#include "mph.h"
void delete_na2_y()
{
```

**if (delphfig("na2_y"))**

**(void)fputs("deleted na2_y successfully", stdout);**

**else**

**(void)fputs("na2_y not present in ram !", stdout);**

**}**

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[addphfig](https://linux.die.net/man/3/addphfig)** (3), **[getphfig](https://linux.die.net/man/3/getphfig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[savephfig](https://linux.die.net/man/3/savephfig)** (3), **[flattenphfig](https://linux.die.net/man/3/flattenphfig)** (3), **[rflattenphfig](https://linux.die.net/man/3/rflattenphfig)** (3).