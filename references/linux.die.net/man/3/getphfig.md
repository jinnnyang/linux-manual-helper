---
title: "getphfig(3): give back pointer to phfig - Linux man page"
source: "https://linux.die.net/man/3/getphfig"
---

# getphfig(3) - Linux man page

## Name

getphfig - give back a pointer to a *phfig*

## Synopsys

```
#include "mph.h"
phfig_list ∗getphfig(figname, mode)
char ∗figname;
char mode;
```

## Parameters

*figname*

Name of the figure to be created *mode* Demanded mode for the figure

## Description

**getphfig** returns a pointer to the figure called *figname* with the warranty that the expected information is present in memory.  
If *mode* is **'A'** then the figure has all its lists filled, else the figure may either be complete or interface only.  
This function allows to completly mask disk access for applications programs. If the figure is in memory, with the specified *mode* , then the function returns the appropriate pointer. Else, the function performs a call to the **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3) and returns a pointer to the loaded figure.

## Return Value

**getphfig** returns a pointer to the wanted figure.

## Errors

**getphfig** cannot give any errors, but the subsequent calls it performs to parsers do. So the source of trouble may be the call to **getphfig** . See **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3) for details.

## Example

```
#include "mph.h"
phfig_list ∗na2_y()
{
```

**/∗ find in memory or load from disk na2_y ∗/**

**return getphfig("na2_y", 'A');**

**}**

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[addphfig](https://linux.die.net/man/3/addphfig)** (3), **[delphfig](https://linux.die.net/man/3/delphfig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[savephfig](https://linux.die.net/man/3/savephfig)** (3), **[flattenphfig](https://linux.die.net/man/3/flattenphfig)** (3), **[rflattenphfig](https://linux.die.net/man/3/rflattenphfig)** (3).