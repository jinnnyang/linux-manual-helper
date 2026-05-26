---
title: "pcre_free_substring(3): Perl-compatible regex - Linux man page"
source: "https://linux.die.net/man/3/pcre_free_substring"
---

# pcre_free_substring(3) - Linux man page

## Name

PCRE - Perl-compatible regular expressions

## Synopsis

**#include <pcre.h>**

**void pcre_free_substring(const char *** *stringptr* **);**

## Description

This is a convenience function for freeing the store obtained by a previous call to **pcre_get_substring()** or **pcre_get_named_substring()** . Its only argument is a pointer to the string.

There is a complete description of the PCRE native API in the **pcreapi** page and a description of the POSIX API in the **pcreposix** page.