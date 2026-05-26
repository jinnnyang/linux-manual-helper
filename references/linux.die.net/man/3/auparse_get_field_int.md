---
title: auparse_get_field_int(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_get_field_int"
---

# auparse_get_field_int(3) - Linux man page

## Name

auparse_get_field_int - get current field's value as an int

## Synopsis

**#include <auparse.h>**

int auparse_get_field_int(auparse_state_t *au);

## Description

auparse_get_field_int allows access to the value as an int of the current field of the current record in the current event.

## Return Value

Returns -1 if there is an error with errno set appropriately or the value if errno is zero.

## See Also

***[auparse_get_field_str](https://linux.die.net/man/3/auparse_get_field_str)** (3)* .

## Author

Steve Grubb