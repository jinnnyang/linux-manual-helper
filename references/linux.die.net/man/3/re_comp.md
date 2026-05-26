---
title: "re_comp(3): BSD regex functions - Linux man page"
source: "https://linux.die.net/man/3/re_comp"
---

# re_comp(3) - Linux man page

## Name

re_comp, re_exec - BSD regex functions

## Synopsis

**#define _REGEX_RE_COMP**  
**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>**  
**#include <[regex.h](https://linux.die.net/include/regex.h)>**

**char *re_comp(char *** *regex* **);**

**int re_exec(char *** *string* **);**

## Description

**re_comp** () is used to compile the null-terminated regular expression pointed to by *regex* . The compiled pattern occupies a static area, the pattern buffer, which is overwritten by subsequent use of **re_comp** (). If *regex* is NULL, no operation is performed and the pattern buffer's contents are not altered.

**re_exec** () is used to assess whether the null-terminated string pointed to by *string* matches the previously compiled *regex* .

## Return Value

**re_comp** () returns NULL on successful compilation of *regex* otherwise it returns a pointer to an appropriate error message.

**re_exec** () returns 1 for a successful match, zero for failure.

## Conforming to

4.3BSD.

## Notes

These functions are obsolete; the functions documented in ***[regcomp](https://linux.die.net/man/3/regcomp)** (3)* should be used instead.

## See Also

***[regcomp](https://linux.die.net/man/3/regcomp)** (3)* , ***[regex](https://linux.die.net/man/7/regex)** (7)* , GNU regex manual

## Referenced By

**[fortune](https://linux.die.net/man/6/fortune)** (6)