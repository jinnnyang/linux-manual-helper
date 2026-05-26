---
title: incatalogfeed(3) - Linux man page
source: "https://linux.die.net/man/3/incatalogfeed"
---

# incatalogfeed(3) - Linux man page

## Name

incatalogfeed - test if cell belongs to the catalog file

## Synopsys

```
#include "mut.h"
int incatalogfeed(figname)
char ∗figname;
```

## Parameter

*figname*

Name of the cell to be checked

## Description

**incatalogfeed** checks a cell represented by its *figname* beeing present in the catalog file with the *'F'* attribut. This means that the cell is a feed through, and does not have a logical equivalent representation while beeing physicaly used.  
This information is mostly needed by routers, since *"logical feed through"* has no design meaning.  
The catalog is the sum of all the catalogs of the cells libraries specified in the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) and **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1). The catalogs of the **[mbk_cata_lib](https://linux.die.net/man/1/mbk_cata_lib)** (1) are the files called **CATAL** , and the **[mbk_work_lib](https://linux.die.net/man/1/mbk_work_lib)** (1) is by default **CATAL** but can be changed to **[mbk_catal_name](https://linux.die.net/man/1/mbk_catal_name)** (1).

## Return Value

**incatalogfeed** returns **0** if the cell does not belong to the catalog with the **'F'** attribut, a value different from **0** if it does.

## Example

```
#include "mut.h"
char ∗tell_if_incatalogfeed(name)
char ∗name;
{
```

**return incatalogfeed(name) ? "Jawohl, mein Herr" : "Nein, danke";**

**}**

## See Also

**mbk** (1), **[incatalog](https://linux.die.net/man/3/incatalog)** (3), **[incatalogdelete](https://linux.die.net/man/3/incatalogdelete)** (3), **[incataloggds](https://linux.die.net/man/3/incataloggds)** (3).

## Referenced By

**[catal](https://linux.die.net/man/5/catal)** (5)