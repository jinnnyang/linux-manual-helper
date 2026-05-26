---
title: "auparse_get_field_str(3): current field's value - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_field_str"
---

# auparse_get_field_str(3) - Linux man page

## Name

auparse_get_field_str - get current field's value

## Synopsis

**#include <auparse.h>**

const char *auparse_get_field_str(auparse_state_t *au);

## Description

auparse_get_field_str allows access to the value in the current field of the current record in the current event.

## Return Value

Returns NULL if an error occurs; otherwise, a pointer to the field's value.

## See Also

***[auparse_get_field_name](https://linux.die.net/man/3/auparse_get_field_name)** (3)* , ***[auparse_interpret_field](https://linux.die.net/man/3/auparse_interpret_field)** (3)* , ***[auparse_next_field](https://linux.die.net/man/3/auparse_next_field)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_get_field_int](https://linux.die.net/man/3/auparse_get_field_int)** (3), **[ausearch-expression](https://linux.die.net/man/5/ausearch-expression)** (5)