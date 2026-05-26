---
title: "memfrob(3): frobnicate memory area - Linux man page"
source: "https://linux.die.net/man/3/memfrob"
---

# memfrob(3) - Linux man page

## Name

memfrob - frobnicate (encrypt) a memory area

## Synopsis

```
#define _GNU_SOURCE             /* See  feature_test_macros (7) */#include
<string.h>
void *memfrob(void *s, size_t n);
```

## Description

The **memfrob** () function encrypts the first *n* bytes of the memory area *s* by exclusive-ORing each character with the number 42. The effect can be reversed by using **memfrob** () on the encrypted memory area.

Note that this function is not a proper encryption routine as the XOR constant is fixed, and is only suitable for hiding strings.

## Return Value

The **memfrob** () function returns a pointer to the encrypted memory area.

## Conforming to

The **memfrob** () function is unique to the GNU C Library.

## See Also

***[strfry](https://linux.die.net/man/3/strfry)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3)