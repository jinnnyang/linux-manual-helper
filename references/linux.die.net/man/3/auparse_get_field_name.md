---
title: "auparse_get_field_name(3): current field's name - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_field_name"
---

# auparse_get_field_name(3) - Linux man page

## Name

auparse_get_field_name - get current field's name

## Synopsis

**#include <auparse.h>**

const char *auparse_get_field_name(auparse_state_t *au);

## Description

auparse_get_field_name allows access to the current field name of the current record in the current event.

## Return Value

Returns NULL if an error occurs; otherwise, a pointer to the field's name.

## See Also

***[auparse_get_field_str](https://linux.die.net/man/3/auparse_get_field_str)** (3)* , ***[auparse_interpret_field](https://linux.die.net/man/3/auparse_interpret_field)** (3)* , ***[auparse_next_field](https://linux.die.net/man/3/auparse_next_field)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_get_field_type](https://linux.die.net/man/3/auparse_get_field_type)** (3)