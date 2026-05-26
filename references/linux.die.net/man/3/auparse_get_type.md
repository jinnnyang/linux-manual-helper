---
title: "auparse_get_type(3): record's type - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_type"
---

# auparse_get_type(3) - Linux man page

## Name

auparse_get_type - get record's type

## Synopsis

**#include <auparse.h>**

int auparse_get_type(auparse_state_t *au);

## Description

auparse_get_type will return the integer value for the current record of the current event.

## Return Value

Returns 0 if an error occurs; otherwise, the record's type.

## See Also

***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb