---
title: auparse_get_record_text(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_get_record_text"
---

# auparse_get_record_text(3) - Linux man page

## Name

auparse_get_record_text - access unparsed record data

## Synopsis

**#include <auparse.h>**

const char *auparse_get_record_text(auparse_state_t *au);

## Description

auparse_get_record_text returns a pointer to the full unparsed record.

## Return Value

Returns NULL if an error occurs; otherwise, a pointer to the record.

## See Also

***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb