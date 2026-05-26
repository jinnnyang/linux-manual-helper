---
title: "unsetenv(3): change/add environment variable - Linux man page"
source: "https://linux.die.net/man/3/unsetenv"
---

# unsetenv(3) - Linux man page

## Name

setenv - change or add an environment variable

## Synopsis

```
#include <stdlib.h>

int setenv(const char *  name  , const char *  value  , int   overwrite  );

int unsetenv(const char *  name  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**setenv** (), **unsetenv** ():
: _BSD_SOURCE || _POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600

## Description

The **setenv** () function adds the variable *name* to the environment with the value *value* , if *name* does not already exist. If *name* does exist in the environment, then its value is changed to *value* if *overwrite* is nonzero; if *overwrite* is zero, then the value of *name* is not changed. This function makes copies of the strings pointed to by *name* and *value* (by contrast with **[putenv](https://linux.die.net/man/3/putenv)** (3)).

The **unsetenv** () function deletes the variable *name* from the environment. If *name* does not exist in the environment, then the function succeeds, and the environment is unchanged.

## Return Value

The **setenv** () function returns zero on success, or -1 on error, with *errno* set to indicate the cause of the error.

The **unsetenv** () function returns zero on success, or -1 on error, with *errno* set to indicate the cause of the error.

## Errors

**EINVAL**

*name* is NULL, points to a string of length 0, or contains an '=' character.

**ENOMEM**

Insufficient memory to add a new variable to the environment.

## Conforming To

4.3BSD, POSIX.1-2001.

## Notes

POSIX.1-2001 does not require **setenv** () or **unsetenv** () to be reentrant.

Prior to glibc 2.2.2, **unsetenv** () was prototyped as returning *void* ; more recent glibc versions follow the POSIX.1-2001-compliant prototype shown in the SYNOPSIS.

## Bugs

POSIX.1-2001 specifies that if *name* contains an '=' character, then **setenv** () should fail with the error **EINVAL** ; however, versions of glibc before 2.3.4 allowed an '=' sign in *name* .

## See Also

**[clearenv](https://linux.die.net/man/3/clearenv)** (3), **[getenv](https://linux.die.net/man/3/getenv)** (3), **[putenv](https://linux.die.net/man/3/putenv)** (3), **[environ](https://linux.die.net/man/7/environ)** (7)

## Referenced By

**[environ](https://linux.die.net/man/5/environ)** (5), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_unsetenv](https://linux.die.net/man/3/explain_unsetenv)** (3), **[explain_unsetenv_or_die](https://linux.die.net/man/3/explain_unsetenv_or_die)** (3), **[sudo_plugin](https://linux.die.net/man/8/sudo_plugin)** (8)