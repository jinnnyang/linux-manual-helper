---
title: cp_hashlist_remove_tail_by_option(3) - Linux man page
source: "https://linux.die.net/man/3/cp_hashlist_remove_tail_by_option"
---

# cp_hashlist_remove_tail_by_option(3) - Linux man page

## Name

cp_hashlist_remove, cp_hashlist_remove_deep, cp_hashlist_remove_by_option, cp_hashlist_remove_head, cp_hashlist_remove_head_by_option, cp_hashlist_remove_tail, cp_hashlist_remove_tail_by_option - remove mappings from a hashlist

## Synopsis

**#include <cprops/hashlist.h>**

**void *cp_hashlist_remove(cp_hashlist *** *list* **, void *** *key* **);  
void *cp_hashlist_remove_deep(cp_hashlist *** *list* **, void *** *key* **);  
void *cp_hashlist_remove_by_option(cp_hashlist *** *list* **,**

**void *** *key* **, int** *mode* **);**

**void *cp_hashlist_remove_head(cp_hashlist *** *list* **);  
void *cp_hashlist_remove_head_by_option(cp_hashlist *** *list* **, int** *mode* **);  
void *cp_hashlist_remove_tail(cp_hashlist *** *list* **);  
void *cp_hashlist_remove_tail_by_option(cp_hashlist *** *list* **, int** *mode* **);**

## Description

**cp_hashlist_remove** attempts to remove the mapping for *key* from hashlist *list* . If **COLLECTION_MODE_MULTIPLE_VALUES** is set all mappings for this key are removed. If **COLLECTION_MODE_DEEP** is set the finalization functions set at table initialization are invoked upon the key and value being removed.

**cp_hashlist_remove_deep** is the same as **cp_hashlist_remove** with the **COLLECTION_MODE_DEEP** bit set.

**cp_hashlist_remove_head** and **cp_hashlist_remove_tail** remove the first and last mappings from the list respectively. **cp_hashlist_remove_head_by_option** and **cp_hashlist_remove_tail_by_option** allow specifying a *mode* other than the current list mode, with the reservation that synchronization behavior is determined by the list mode and is not affected by the *mode* parameter.

## Return Value

**cp_hashlist_remove** and **cp_hashlist_remove_deep** return a pointer to the last removed value - which may no longer be valid if the memory it points to is released by the finalization function, or **NULL** if no mapping was found for *key* .

## See Also

**[cp_hashlist_create](https://linux.die.net/man/3/cp_hashlist_create)** (3), **[cp_hashlist_set_mode](https://linux.die.net/man/3/cp_hashlist_set_mode)** (3)