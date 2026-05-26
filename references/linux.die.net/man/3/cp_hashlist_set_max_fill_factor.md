---
title: cp_hashlist_set_max_fill_factor(3) - Linux man page
source: "https://linux.die.net/man/3/cp_hashlist_set_max_fill_factor"
---

# cp_hashlist_set_max_fill_factor(3) - Linux man page

## Name

cp_hashlist_set_min_fill_factor, cp_hashlist_set_max_fill_factor - set minimal/maximal fill factors for internal table resizing

## Synopsis

#include <cprops/hashlist.h>

**int cp_hashlist_set_min_fill_factor(cp_hashlist *** *list* **, int** *factor* **);**  
**int cp_hashlist_set_max_fill_factor(cp_hashlist *** *list* **, int** *factor* **);**

## Description

*factor* is the fill factor in percent beyond which an internal table resize will be triggered upon entry removal ( **cp_hashlist_set_min_fill_factor** ) or insertion ( **cp_hashlist_set_max_fill_factor** ). The default values are 5 and 70 respectively.

Resizing may be disabled completely by setting the **COLLECTION_MODE_NORESIZE** bit on the list's mode.

## Return Value

**cp_hashlist_set_min_fill_factor** and **cp_hashlist_set_max_fill_factor** return 0 on success or -1 on locking failure.

## See Also

***[cp_hashlist_set_min_size](https://linux.die.net/man/3/cp_hashlist_set_min_size)** (3)* , ***[cp_hashlist_set_mode](https://linux.die.net/man/3/cp_hashlist_set_mode)** (3)*

## Referenced By

**[cp_hashlist_create](https://linux.die.net/man/3/cp_hashlist_create)** (3), **[cp_hashlist_insert](https://linux.die.net/man/3/cp_hashlist_insert)** (3)