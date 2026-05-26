---
title: "ausearch_clear(3): clear search parameters - Linux man page"
source: "https://linux.die.net/man/3/ausearch_clear"
---

# ausearch_clear(3) - Linux man page

## Name

ausearch_clear - clear search parameters

## Synopsis

**#include <auparse.h>**

void ausearch_clear(auparse_state_t *au);

## Description

ausearch_clear clears any search parameters stored in the parser instance and frees memory associated with it.

## Return Value

None.

## See Also

***[ausearch_add_item](https://linux.die.net/man/3/ausearch_add_item)** (3)* , ***[ausearch_add_regex](https://linux.die.net/man/3/ausearch_add_regex)** (3)* .

## Author

Steve Grubb

## Referenced By

**[ausearch_add_expression](https://linux.die.net/man/3/ausearch_add_expression)** (3), **[ausearch_add_interpreted_item](https://linux.die.net/man/3/ausearch_add_interpreted_item)** (3), **[ausearch_add_timestamp_item](https://linux.die.net/man/3/ausearch_add_timestamp_item)** (3), **[ausearch_set_stop](https://linux.die.net/man/3/ausearch_set_stop)** (3)