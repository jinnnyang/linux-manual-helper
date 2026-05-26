---
title: incatalog(3) - Linux man page
source: "https://linux.die.net/man/3/incatalog"
---

# incatalog(3) - Linux man page

## Name

incatalog - test if cell belongs to the catalog file

## Synopsys

```
#include "mut.h"
int incatalog(figname)
char ∗figname;
```

## Parameter

*figname*

Name of the cell to be checked

## Description

**incatalog** checks a cell represented by its *figname* beeing present in the catalog file with the **'C'** attribut.  
This means that when flattening, the hierachy destruction stops when encountering a cell belonging to the catalog. This is meant for both logical and physical views, of course.  
The catalog is the sum of all the catalogs of the cells libraries specified in the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) and **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). The catalogs of the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) are the files called **CATAL** , and the **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1) is by default **CATAL** but can be changed to **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1).

## Return Value

**incatalog** returns **0** if the cell does not belong to the catalog with the **'C'** attribut, a value different from **0** if it does.

## Example

```
#include "mut.h"
char ∗tell_if_incatalog(name)
char ∗name;
{
```

**return incatalog(name) ? "Jawohl, mein Herr" : "Nein, danke";**

**}**

## See Also

**mbk** (1), **[incatalogfeed](https://linux.die.net/man/3/incatalogfeed)** (3), **[incatalogdelete](https://linux.die.net/man/3/incatalogdelete)** (3), **[incataloggds](https://linux.die.net/man/3/incataloggds)** (3), **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1), **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1), **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1).

## Referenced By

**[catal](https://linux.die.net/man/5/catal)** (5), **[rflattenlofig](https://linux.die.net/man/3/rflattenlofig)** (3), **[rflattenphfig](https://linux.die.net/man/3/rflattenphfig)** (3)