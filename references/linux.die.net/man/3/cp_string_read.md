---
title: cp_string_read(3) - Linux man page
source: "https://linux.die.net/man/3/cp_string_read"
---

# cp_string_read(3) - Linux man page

## Name

cp_string_read - read a string from an open file descriptor

## Synopsis

#include <cprops/str.h>

**cp_string *cp_string_read(int** *fd* **, int** *len* **);**

## Description

**cp_string_read** creates a new **cp_string** and reads up to *len* bytes from the open file descriptor *fd* , or if *len* is 0, reading continues until EOF is encountered.  
**cp_string_read** returns on any error, regardless of the number of bytes read.

## Return Value

a newly allocated **cp_string** structure or **NULL** if the read failed or the string could not be allocated.

## See Also

***[cp_string_write](https://linux.die.net/man/3/cp_string_write)** (3)*