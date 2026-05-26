---
title: rkunmountdic(3) - Linux man page
source: "https://linux.die.net/man/3/rkunmountdic"
---

# rkunmountdic(3) - Linux man page

## Name

***RkUnmountDic*** - unmount a dictionary from the dictionary list

## Synopsis

```
#include <canna/RK.h>
int RkUnmountDic(cxnum, dicname)
int cxnum;
char *dicname;
```

## Description

*RkUnmountDic* unmounts the dictionary named by *dicname* from the dictionary list. The dictionary thus unmounted is removed from the next run of kana-kanji conversion.

The dictionary to be unmounted must have already been mounted in the present context.

## Return Value

This function returns ***0*** if successful; otherwise it returns ***-1*** .

## See Also

***RkMountDic*** (3)