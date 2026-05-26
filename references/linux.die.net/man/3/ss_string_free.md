---
title: "ss_string_free(3): frees allocated memory for - Linux man page"
source: "https://linux.die.net/man/3/ss_string_free"
---

# ss_string_free(3) - Linux man page

## Name

ss_string_free, ss_string_gc_free - frees allocated memory for

ss_string objects

## Synopsis

**#include <sstrings2.h>**

**Linking with -lsstrings2**

**char *ss_string_free(ss_string *** *string* **, int** *free_cstring* **);**  
**void ss_string_gc_free(const char *** *str* **);**

## Description

**ss_string_free** frees the allocated memory of *string* (a **ss_string** object) that has been initialized with **ss_string_new** . If *free_cstring* is a non-0 number then the allocated memory of the C-string is freed, too. Otherwise the C-string is not freed and **ss_string_free** returns a pointer to the C-string. In that case the C-String has to be freed using **ss_string_gc_free** .

**ss_string_gc_free** frees the allocated space of the C-String saved in a **ss_string** object. This function should be used if **ss_string_free** is called with a non-0 parameter for *free_cstring* . If the garbage collector is disabled then you can use ***[free](https://linux.die.net/man/3/free)** (3)* as well.

### Returning value

**ss_string_free** returns a pointer to the C-String if *free_cstring* has a non-0 value, NULL otherwise

## Example

> ```
> #include <sstrings2.h>
> int main(void)
> {
>     ss_string *str;
>     char *tmp;
>     str = ss_string_new("Hello");
>     if(!str)
>         return 1;
>     ...
>     /* first option */
>     ss_string_free(str, 1);
>     /* second option */
>     tmp = ss_string_free(str, 0);
>     do_something_with(str);
>     ss_free_gc_free(str);
>     return 0;
> }
> ```

## Bugs

Please send your bug reports to [yanezp@informatik.uni-freiburg.de](mailto:yanezp@informatik.uni-freiburg.de)

## See Also

***[ss_string_new](https://linux.die.net/man/3/ss_string_new)** (3)* , ***ss_string_gc_free** (3)*

## Referenced By

**[ss_string_enable_gc](https://linux.die.net/man/3/ss_string_enable_gc)** (3), **[sstrings2](https://linux.die.net/man/5/sstrings2)** (5)