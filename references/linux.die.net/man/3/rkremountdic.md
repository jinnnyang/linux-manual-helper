---
title: rkremountdic(3) - Linux man page
source: "https://linux.die.net/man/3/rkremountdic"
---

# rkremountdic(3) - Linux man page

## Name

***RkRemountDic*** - modify the priority order of a dictionary already in the dictionary list

## Synopsis

```
#include <canna/RK.h>
int RkRemountDic(cxnum, dicname, pos)
int cxnum;
char *dicname;
int pos;
```

## Description

*RkRemountDic* modifies the priority order of A dictionary already in the dictionary list. It moves a dictionary already mounted in the dictionary list to the end of the list if *pos* is 0, otherwise, to the beginning of the list.

## Return Value

This function returns ***0*** if successful; otherwise, it returns ***-1*** .

## See Also

***RkMountDic*** (3)