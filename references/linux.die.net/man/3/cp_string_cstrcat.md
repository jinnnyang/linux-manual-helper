---
title: cp_string_cstrcat(3) - Linux man page
source: "https://linux.die.net/man/3/cp_string_cstrcat"
---

# cp_string_cstrcat(3) - Linux man page

## Name

cp_string_cstrcat - concatenate a null terminated string to a cp_string

## Synopsis

#include <cprops/str.h>

**cp_string *cp_string_cstrcat(cp_string *** *str* **, char *** *appendum* **);**

## Description

**cp_string_cstrcat** copies the string represented by *src* to the end of *dst* . If necessary the internal buffer of the destination string is reallocated to accomodate for the source string.

## Return Value

the *dst* parameter on success or **NULL** on failure.

## See Also

***[cp_string_cat](https://linux.die.net/man/3/cp_string_cat)** (3)* , ***[cp_string_cat_bin](https://linux.die.net/man/3/cp_string_cat_bin)** (3)*