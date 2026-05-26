---
title: "auparse_first_field(3): reposition field cursor - Linux man page"
source: "https://linux.die.net/man/3/auparse_first_field"
---

# auparse_first_field(3) - Linux man page

## Name

auparse_first_field - reposition field cursor

## Synopsis

**#include <auparse.h>**

int auparse_first_field(auparse_state_t *au);

## Description

auparse_first_field repositions the library's internal cursor to point to the first field of the current record in the current event.

## Return Value

Returns 0 if there is no event data; otherwise, 1 for success.

## See Also

***[auparse_next_field](https://linux.die.net/man/3/auparse_next_field)** (3)* .

## Author

Steve Grubb