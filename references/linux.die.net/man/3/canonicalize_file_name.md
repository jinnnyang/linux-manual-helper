---
title: canonicalize_file_name(3) - Linux man page
source: "https://linux.die.net/man/3/canonicalize_file_name"
---

# canonicalize_file_name(3) - Linux man page

## Name

canonicalize_file_name - return the canonicalized absolute pathname

## Synopsis

**#define _GNU_SOURCE** /* See ***[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)* */  
**#include <[stdlib.h](https://linux.die.net/include/stdlib.h)>**

**char *canonicalize_file_name(const char *** *path* **);**

## Description

The **canonicalize_file_name** () function returns a null-terminated string containing the canonicalized absolute pathname corresponding to *path* . In the returned string, symbolic links are resolved, as are *.* and *..* pathname components. Consecutive slash ( */* ) characters are replaced by a single slash.

The returned string is dynamically allocated by **canonicalize_file_name** () and the caller should deallocate it with ***[free](https://linux.die.net/man/3/free)** (3)* when it is no longer required.

The call *canonicalize_file_name(path)* is equivalent to the call:

realpath(path, NULL);

## Conforming to

This function is a GNU extension.

## Return Value

On success, **canonicalize_file_name** () returns a null-terminated string. On error (e.g., a pathname component is unreadable or does not exist), **canonicalize_file_name** () returns NULL and sets *errno* to indicate the error.

## Errors

See ***[realpath](https://linux.die.net/man/3/realpath)** (3)* .

## See Also

***[readlink](https://linux.die.net/man/2/readlink)** (2)* , ***[realpath](https://linux.die.net/man/3/realpath)** (3)*