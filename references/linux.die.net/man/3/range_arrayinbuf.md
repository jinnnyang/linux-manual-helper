---
title: range_arrayinbuf(3) - Linux man page
source: "https://linux.die.net/man/3/range_arrayinbuf"
---

# range_arrayinbuf(3) - Linux man page

## Name

range_arrayinbuf - range check for array in buffer

## Syntax

**#include <rangecheck.h>**

int **range_arrayinbuf** (const void* buf,size_t len, const void* arraystart,  
size_t elements,size_t membersize);

## Description

range_arrayinbuf checks that the array starting at *arraystart* consisting of *elements* members of size *membersize* each starts and ends within the buffer *buf* [0.. *len* -1].

If the array is 0-terminated and you don't know the length beforehand, use range_strinbuf, range_str2inbuf or range_str4inbuf instead.

## Return Value

If the buffer is implausible (buf is NULL or buf+len has an integer overflow), return 0.

If the array is implausible (arraystart is NULL, elements*membersize overflows, or calculating the byte offset of the last element overflows), return 0.

If the first or last element of the array points before or after the buffer, return 0.

Otherwise, return 1.

## See Also

***[rangecheck](https://linux.die.net/man/3/rangecheck)** (3)*