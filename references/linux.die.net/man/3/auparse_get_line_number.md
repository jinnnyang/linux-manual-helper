---
title: auparse_get_line_number(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_get_line_number"
---

# auparse_get_line_number(3) - Linux man page

## Name

auparse_get_line_number - get line number where record was found

## Synopsis

**#include <auparse.h>**

unsigned int auparse_get_line_number(auparse_state_t *au);

## Description

auparse_get_line_number will return the source input line number for the current record of the current event. Line numbers start at 1. If the source input type is AUSOURCE_FILE_ARRAY the line numbering will reset back to 1 each time a new life in the file array is opened.

## Return Value

Returns the line number. Line numbers are 1 based, a zero value indicates the line number information is unavailable.

## See Also

***[auparse_get_filename](https://linux.die.net/man/3/auparse_get_filename)** (3)* . ***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

John Dennis