---
title: "addseverity(3): introduce new severity classes - Linux man page"
source: "https://linux.die.net/man/3/addseverity"
---

# addseverity(3) - Linux man page

## Name

addseverity - introduce new severity classes

## Synopsis

```
#include <fmtmsg.h>

int addseverity(int   severity  , const char *  s  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**addseverity** (): _SVID_SOURCE

## Description

This function allows the introduction of new severity classes which can be addressed by the *severity* argument of the **[fmtmsg](https://linux.die.net/man/3/fmtmsg)** (3) function. By default that latter function only knows how to print messages for severity 0-4 (with strings (none), HALT, ERROR, WARNING, INFO). This call attaches the given string *s* to the given value *severity* . If *s* is NULL, the severity class with the numeric value *severity* is removed. It is not possible to overwrite or remove one of the default severity classes. The severity value must be nonnegative.

## Return Value

Upon success, the value **MM_OK** is returned. Upon error, the return value is **MM_NOTOK** . Possible errors include: out of memory, attempt to remove a nonexistent or default severity class.

## Versions

**addseverity** () is provided in glibc since version 2.1.

## Conforming To

This function is not specified in the X/Open Portability Guide although the **[fmtmsg](https://linux.die.net/man/3/fmtmsg)** (3) function is. It is available on System V systems.

## Notes

New severity classes can also be added by setting the environment variable **SEV_LEVEL** .

## See Also

**[fmtmsg](https://linux.die.net/man/3/fmtmsg)** (3)