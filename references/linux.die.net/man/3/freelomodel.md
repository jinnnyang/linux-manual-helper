---
title: freelomodel(3) - Linux man page
source: "https://linux.die.net/man/3/freelomodel"
---

# freelomodel(3) - Linux man page

## Name

freelomodel - free a **lofig_list** for temporary models

## Synopsys

```
#include "mlo.h"
void freelomodel(ptmodel)
lofig_list ∗ptmodel;
```

## Parameter

*ptmodel*

Pointer to the model list to be freed

## Description

**freelomodel** free the **lofig_list** pointed to by *ptmodel* . All the elements of the list are given back to the system.

## Example

```
#include "mlo.h"
void end_of_parse() /∗ erase model list ∗/
{
```

**freelomodel(MODEL);**

**}**

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[addlomodel](https://linux.die.net/man/3/addlomodel)** (3), **[getlomodel](https://linux.die.net/man/3/getlomodel)** (3).