---
title: gcvt(3) - Linux man page
source: "https://linux.die.net/man/3/gcvt"
---

# gcvt(3) - Linux man page

## Name

gcvt - convert a floating-point number to a string

## Synopsis

```
#include <stdlib.h>

char *gcvt(double   number  , size_t   ndigit  , char *  buf  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**gcvt** ():
: Since glibc 2.12:
: 
  ```
  _SVID_SOURCE ||
      (_XOPEN_SOURCE >= 500 ||
          _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED) &&
      !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600)
  ```
: Before glibc 2.12:
: _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

The **gcvt** () function converts *number* to a minimal length null-terminated ASCII string and stores the result in *buf* . It produces *ndigit* significant digits in either **[printf](https://linux.die.net/man/3/printf)** (3) F format or E format.

## Return Value

The **gcvt** () function returns the address of the string pointed to by *buf* .

## Conforming To

Marked as LEGACY in POSIX.1-2001. POSIX.1-2008 removes the specification of **gcvt** (), recommending the use of **[sprintf](https://linux.die.net/man/3/sprintf)** (3) instead (though **[snprintf](https://linux.die.net/man/3/snprintf)** (3) may be preferable).

## See Also

**[ecvt](https://linux.die.net/man/3/ecvt)** (3), **[fcvt](https://linux.die.net/man/3/fcvt)** (3), **[sprintf](https://linux.die.net/man/3/sprintf)** (3)

## Referenced By

**[qfcvt](https://linux.die.net/man/3/qfcvt)** (3)