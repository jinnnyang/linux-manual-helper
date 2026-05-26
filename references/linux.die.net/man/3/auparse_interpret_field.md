---
title: auparse_interpret_field(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_interpret_field"
---

# auparse_interpret_field(3) - Linux man page

## Name

auparse_interpret_field - get current field's value interpreted

## Synopsis

**#include <auparse.h>**

const char *auparse_interpret_field(auparse_state_t *au);

## Description

auparse_interpret_field allows access to the interpreted value in the current field of the current record in the current event. The returned value will be destroyed if you call this function again. If you need to interpret another field and keep this value, you will have to copy it for later use.

Examples of things that could be interpreted are: uid, gid, syscall numbers, exit codes, file paths, socket addresses, permissions, modes, and capabilities. There are likely to be more in the future. If a value cannot be interpreted, its original value is returned.

## Return Value

Returns NULL if there is an error otherwise a pointer to the interpreted value.

## See Also

***[auparse_get_field_str](https://linux.die.net/man/3/auparse_get_field_str)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_get_field_name](https://linux.die.net/man/3/auparse_get_field_name)** (3), **[ausearch-expression](https://linux.die.net/man/5/ausearch-expression)** (5), **[ausearch_add_interpreted_item](https://linux.die.net/man/3/ausearch_add_interpreted_item)** (3)