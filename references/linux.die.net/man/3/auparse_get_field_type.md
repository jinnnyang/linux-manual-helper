---
title: auparse_get_field_type(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_get_field_type"
---

# auparse_get_field_type(3) - Linux man page

## Name

auparse_get_field_type - get current field's data type

## Synopsis

**#include <auparse.h>**

int auparse_get_field_type(auparse_state_t *au);

## Description

auparse_get_field_type returns a value from the auparse_type_t enum that describes the kind of data in the current field of the current record in the current event.

## Return Value

Returns AUPARSE_TYPE_UNCLASSIFIED if the field's data type has no known description or is an integer. Otherwise it returns another enum. Fields with the type AUPARSE_TYPE_ESCAPED must be interpretted to access their value since those field's raw value is encoded.

## See Also

***[auparse_get_field_name](https://linux.die.net/man/3/auparse_get_field_name)** (3)* .

## Author

Steve Grubb