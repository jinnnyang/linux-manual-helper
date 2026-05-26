---
title: "ausearch_add_regex(3): use regex search rule - Linux man page"
source: "https://linux.die.net/man/3/ausearch_add_regex"
---

# ausearch_add_regex(3) - Linux man page

## Name

ausearch_add_regex - use regular expression search rule

## Synopsis

**#include <auparse.h>**

int ausearch_add_regex(auparse_state_t *au, const char *expr);

## Description

ausearch_add_regex adds one search condition based on a regular expression to the current audit search expression. The search conditions can then be used to scan logs, files, or buffers for something of interest. The regular expression follows the posix extended regular expression conventions, and is matched against the full record (without interpreting field values).

If an existing search expression *E* is already defined, this function replaces it by **( *E **&& *this_regexp **)******** .

## Return Value

Returns -1 if an error occurs; otherwise, 0 for success.

## See Also

***[ausearch_add_expression](https://linux.die.net/man/3/ausearch_add_expression)** (3)* , ***[ausearch_add_item](https://linux.die.net/man/3/ausearch_add_item)** (3)* , ***[ausearch_clear](https://linux.die.net/man/3/ausearch_clear)** (3)* , ***[ausearch_next_event](https://linux.die.net/man/3/ausearch_next_event)** (3)* , ***[regcomp](https://linux.die.net/man/3/regcomp)** (3)* .

## Author

Steve Grubb

## Referenced By

**[ausearch_add_interpreted_item](https://linux.die.net/man/3/ausearch_add_interpreted_item)** (3), **[ausearch_add_timestamp_item](https://linux.die.net/man/3/ausearch_add_timestamp_item)** (3), **[ausearch_set_stop](https://linux.die.net/man/3/ausearch_set_stop)** (3)