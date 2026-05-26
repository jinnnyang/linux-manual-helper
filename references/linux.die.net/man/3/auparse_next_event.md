---
title: "auparse_next_event(3): next event - Linux man page"
source: "https://linux.die.net/man/3/auparse_next_event"
---

# auparse_next_event(3) - Linux man page

## Name

auparse_next_event - get the next event

## Synopsis

**#include <auparse.h>**

int auparse_next_event(auparse_state_t *au);

## Description

auparse_next_event will position the cursors at the first field of the first record of the next event in a file or buffer. It does not skip events or honor any search criteria that may be stored.

## Return Value

Returns -1 if an error occurs, 0 if there's no data, 1 for success.

## See Also

***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_find_field_next](https://linux.die.net/man/3/auparse_find_field_next)** (3), **[auparse_first_record](https://linux.die.net/man/3/auparse_first_record)** (3)