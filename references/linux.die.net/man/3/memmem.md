---
title: "memmem(3): locate substring - Linux man page"
source: "https://linux.die.net/man/3/memmem"
---

# memmem(3) - Linux man page

## Name

memmem - locate a substring

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */#include <string.h>
void *memmem(const void *haystack, size_t haystacklen,             const
void *needle, size_t needlelen);
```

## Description

The **memmem** () function finds the start of the first occurrence of the substring *needle* of length *needlelen* in the memory area *haystack* of length *haystacklen* .

## Return Value

The **memmem** () function returns a pointer to the beginning of the substring, or NULL if the substring is not found.

## Conforming to

This function is a GNU extension.

## Bugs

This function was broken in Linux libraries up to and including libc 5.0.9; there the *needle* and *haystack* arguments were interchanged, and a pointer to the end of the first occurrence of *needle* was returned.

Both old and new libc's have the bug that if *needle* is empty, *haystack-1* (instead of *haystack* ) is returned. And glibc 2.0 makes it worse, returning a pointer to the last byte of *haystack* . This is fixed in glibc 2.1.

## See Also

***[strstr](https://linux.die.net/man/3/strstr)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3)