---
title: "rflattenphfig(3): recursivly flatten figure - Linux man page"
source: "https://linux.die.net/man/3/rflattenphfig"
---

# rflattenphfig(3) - Linux man page

## Name

rflattenphfig - recursivly flatten a figure

## Synopsys

```
#include "mph.h"
void rflattenphfig(ptfig, concat, catal)
phfig_list ∗ptfig;
char concat;
char catal;
```

## Parameters

*ptfig*

Pointer to a physical figure

*concat*

Name generation mode

*catal*

End level choice

## Description

**rflattenphfig** recursivly flattens all the instances of the figure pointed to by *ptfig* .  
The *concat* argument can take either the value **YES** in which case the name of the objects comming from instances are named *insname'X'objectname* , where *'X'* is the caracter set int the **[mbk_separ](https://linux.die.net/man/1/mbk_separ)** (1) environment variable, or the value **NO** , and then the object name remains inchanged. This is quite dangerous since name unicity is no more warrantied, and may cause the flatten to fail. See **[mbk_separ](https://linux.die.net/man/1/mbk_separ)** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3) and **[concatname](https://linux.die.net/man/3/concatname)** (3) for details.  
The *catal* argument may be set to **NO** , in which case flattening stops at the transistor level, all hierachies and instances have desapeard, only terminal elements remains. If set to **YES** , flattening stops when it encounters an instance model beeing present in the catalog file, set by the **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1) environment variable. See **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1) and **[incatalog](https://linux.die.net/man/3/incatalog)** (3) for details.

## Errors

No errors can directly result from a call to **rflattenphfig** , but since it uses many other mbk functions, it may be a good error starting point.

## Example

```
#include "mph.h"
void flatten_my_amd2901()
{
phins_list ∗pt;
```

**pt = getphfig("my_amd2901", 'A');**

**rflattenphfig(pt, YES, YES);**

**pt->NAME = "my_flattened_amd2901";**

**savephfig(pt);**

**}**

## See Also

**mbk** (1), **[incatalog](https://linux.die.net/man/3/incatalog)** (3), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[addphfig](https://linux.die.net/man/3/addphfig)** (3), **[getphfig](https://linux.die.net/man/3/getphfig)** (3), **[delphfig](https://linux.die.net/man/3/delphfig)** (3), **[loadphfig](https://linux.die.net/man/3/loadphfig)** (3), **[savephfig](https://linux.die.net/man/3/savephfig)** (3), **[flattenphfig](https://linux.die.net/man/3/flattenphfig)** (3), **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1).