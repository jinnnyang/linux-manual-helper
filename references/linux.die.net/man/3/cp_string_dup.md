---
title: "cp_string_dup(3): duplicate cp_string - Linux man page"
source: "https://linux.die.net/man/3/cp_string_dup"
---

# cp_string_dup(3) - Linux man page

## Name

cp_string_dup - duplicate a cp_string

## Synopsis

#include <cprops/str.h>

**cp_string *cp_string_dup(cp_string *** *src* **);**

## Description

**cp_string_dup** creates a **cp_string** , copies the content of the *src* string and returns the resulting string.

## Return Value

the newly allocated **cp_string** structure on success or **NULL** on failure. **cp_string_dup** may fail on systems where ***[malloc](https://linux.die.net/man/3/malloc)** (3)* might fail.

## See Also

***[cp_string_cstrdup](https://linux.die.net/man/3/cp_string_cstrdup)** (3)* , ***[malloc](https://linux.die.net/man/3/malloc)** (3)*

## Referenced By

**[cp_string_create](https://linux.die.net/man/3/cp_string_create)** (3)