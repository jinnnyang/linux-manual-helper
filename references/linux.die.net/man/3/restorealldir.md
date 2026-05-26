---
title: restorealldir(3) - Linux man page
source: "https://linux.die.net/man/3/restorealldir"
---

# restorealldir(3) - Linux man page

## Name

restorealldir - restore all instances' connectors directions

## Synopsys

```
#include "mlo.h"
int restorealldir(ptfig)
lofig_list ∗ptfig;
```

## Parameter

*ptfig*

Pointer to a lofig_list

## Description

The **restorealldir** function restores the directions of all the connectors of the instances. Each instance model logical view is loaded, and the **restoredirvbe** function applied. If a model doesn't have a **vbe** file on the path, the **restorealldir** and **guessextdir** functions are used on the model.  
It is the charge of the user to delete the models loaded in memory for the function purpose.

## Return Value

**restorealldir** returns **1** on success, **0** if there is an error while reading the vbe file.

## Error

**restorealldir** cannot give any errors, but the function use **restoredirvbe** that can give errors reading vbe files. see **restoredirvbe** for details.

## Example

```
#include "mut.h"
#include "mlo.h"
lofig_list ∗ getgoodlofig(figname, mode)
char ∗figname;
char mode;
{
lofig_list ∗ptfig;
```

**ptfig = getlofig(figname, mode);**

**restorealldir(ptfig);**

**return ptfig;**

**}**

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[locon](https://linux.die.net/man/3/locon)** (3), **[getlofig](https://linux.die.net/man/3/getlofig)** (3), **[restoredirvbe](https://linux.die.net/man/3/restoredirvbe)** (3). **[guessextdir](https://linux.die.net/man/3/guessextdir)** (3).