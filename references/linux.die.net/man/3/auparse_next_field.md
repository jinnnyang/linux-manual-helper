---
title: "auparse_next_field(3): move field cursor - Linux man page"
source: "https://linux.die.net/man/3/auparse_next_field"
---

# auparse_next_field(3) - Linux man page

## Name

auparse_next_field - move field cursor

## Synopsis

**#include <auparse.h>**

int auparse_next_field(auparse_state_t *au);

## Description

auparse_next_field moves the library's internal cursor to point to the next field in the current record of the current event.

## Return Value

Returns 0 if no more fields exist and 1 for success.

## See Also

***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_first_field](https://linux.die.net/man/3/auparse_first_field)** (3), **[auparse_get_field_name](https://linux.die.net/man/3/auparse_get_field_name)** (3), **[auparse_get_field_str](https://linux.die.net/man/3/auparse_get_field_str)** (3)