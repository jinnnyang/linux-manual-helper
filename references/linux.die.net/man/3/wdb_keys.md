---
title: wdb_keys(3) - Linux man page
source: "https://linux.die.net/man/3/wdb_keys"
---

# wdb_keys(3) - Linux man page

## Name

wdb_keys

## Synopsis

```
#include <util/wdb.h>

NEOERR * wdb_keys (WDB *wdb, char **primary_key, ULIST **data);
```

## Arguments

wdb - open database

## Description

this function returns the key

and column names for the current database

## Return Value

primary_key - pointer to the primary key  
data - pointer to a ULIST of the columns.  
both of these are allocated structures, you can clear data  
with uListDestroy (data, ULIST_FREE)

## See Also

***wdb_destroy** (3)* , ***wdbr_delete** (3)* , ***wdb_update** (3)* , ***wdbr_dump** (3)* , ***wdb_save** (3)* , ***wdbr_create** (3)* , ***wdbr_destroy** (3)* , ***wdb_attr_set** (3)* , ***wdb_attr_next** (3)* , ***wdb_open** (3)* , ***wdb_column_exchange** (3)* , ***wdbr_set** (3)* , ***wdb_column_insert** (3)* , ***wdbr_save** (3)* , ***wdbr_next** (3)* , ***wdb_keys** (3)* , ***wdb_column_delete** (3)* , ***wdbc_create** (3)* , ***wdbr_get** (3)* , ***wdb_attr_get** (3)* , ***wdbr_find** (3)* , ***wdbr_lookup** (3)* , ***wdb_create** (3)* , ***wdbc_destroy** (3)* , **wdb_column_update**