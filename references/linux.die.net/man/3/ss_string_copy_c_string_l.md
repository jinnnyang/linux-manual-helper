---
title: "ss_string_copy_c_string_l(3): copies string - Linux man page"
source: "https://linux.die.net/man/3/ss_string_copy_c_string_l"
---

# ss_string_copy_c_string_l(3) - Linux man page

## Name

ss_string_copy, ss_string_copy_c_string, ss_string_c_string_l - copies a string

## Sinopsys

**#include <sstrings2.h>**

**Linking with -lsstrings2**

**int ss_string_copy(ss_string *** *dest* **, const ss_string *** *src* **);**  
**int ss_string_copy_c_string(ss_string *** *dest* **, const char *** *src* **);**  
**int ss_string_copy_c_string_l(ss_string *** *dest* **, const char *** *src* **, size_t** *len* **);**

## Description

**ss_string_copy** copies the string saved in *src* to the string saved in *dest* (like ***[strcpy](https://linux.die.net/man/3/strcpy)** (3)* ). Note that both **ss_string** objects have to be initialized with **ss_string_new** .

**ss_string_copy_c_string** copies the C-String pointed to by *src* to the string saved in *dest* . Note that **dest** must be a valid **ss_string** object.

**ss_string_copy_c_string_l** works like **ss_string_copy_c_string** . The third parameter, *len* , is the right length of *src* . Note that this function does not check whether *len* is the right length of *src* .

### Returning value

The functions return 1 on success, 0 otherwise.

### Error values for ss_errno

*SS_NULL* is a parameter is NULL

*SS_NOMEM* if there

is no more memory left

*SS_EINVAL* if the **ss_string** objects are invalid

## Bugs

Please send your bug reports to [yanezp@informatik.uni-freiburg.de](mailto:yanezp@informatik.uni-freiburg.de)

## See Also

***[ss_string_new](https://linux.die.net/man/3/ss_string_new)** (3)* , ***[ss_string_append](https://linux.die.net/man/3/ss_string_append)** (3)* , ***ss_string_copy** (3) **ss_string_copy_c_string** (3)* , ***ss_string_copy_c_string_l** (3)*

## Referenced By

**[sstrings2](https://linux.die.net/man/5/sstrings2)** (5)