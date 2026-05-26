---
title: incataloggds(3) - Linux man page
source: "https://linux.die.net/man/3/incataloggds"
---

# incataloggds(3) - Linux man page

## Name

incataloggds - test if cell belongs to the catalog file

## Synopsys

```
#include "mut.h"
int incataloggds(figname)
char ∗figname;
```

## Parameter

*figname*

Name of the cell to be checked

## Description

**incataloggds** checks a cell represented by its *figname* beeing present in the catalog file with the **'G'** attribut. This means that the cell is a phantom of a gds cell.  
This is useful when traducing a symbolic layout into physical one, because then the **'G'** attribued cells are not to be translated, but just replaced in the output. This is mostly used for pads.  
The catalog is the sum of all the catalogs of the cells libraries specified in the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) and **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). The catalogs of the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) are the files called **CATAL** , and the **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1) is by default **CATAL** but can be changed to **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1).

## Return Value

**incataloggds** returns **0** if the cell does not belong to the catalog with the **'G'** attribut, a value different from **0** if it does.

## Example

```
#include "mut.h"
char ∗tell_if_incataloggds(name)
char ∗name;
{
```

**return incataloggds(name) ? "Jawohl, es ist ein pad" : "Nein, keine";**

**}**

## See Also

**mbk** (1), **[incatalog](https://linux.die.net/man/3/incatalog)** (3), **[incatalogdelete](https://linux.die.net/man/3/incatalogdelete)** (3), **[incatalogfeed](https://linux.die.net/man/3/incatalogfeed)** (3).

## Referenced By

**[catal](https://linux.die.net/man/5/catal)** (5)