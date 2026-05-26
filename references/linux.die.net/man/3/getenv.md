---
title: "getenv(3): environment variable - Linux man page"
source: "https://linux.die.net/man/3/getenv"
---

# getenv(3) - Linux man page

## Name

getenv, secure_getenv - get an environment variable

## Synopsis

```
#include <stdlib.h>

char *getenv(const char *  name  );

char *secure_getenv(const char *  name  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**secure_getenv** (): _GNU_SOURCE

## Description

The **getenv** () function searches the environment list to find the environment variable *name* , and returns a pointer to the corresponding *value* string.

The GNU-specific **secure_getenv** () function is just like **getenv** () except that it returns NULL in cases where "secure execution" is required. Secure execution is required if one of the following conditions was true when the program run by the calling process was loaded:

*

the process's effective user ID did not match its real user ID or the process's effective group ID did not match its real group ID (typically this is the result of executing a set-user-ID or set-group-ID program);

*

the effective capability bit was set on the executable file; or

*

the process has a nonempty permitted capability set.
Secure execution may also required if triggered by some Linux security modules.

The **secure_getenv** () function is intended for use in general-purpose libraries to avoid vulnerabilities that could occur if set-user-ID or set-group-ID programs accidentally trusted the environment.

## Return Value

The **getenv** () function returns a pointer to the value in the environment, or NULL if there is no match.

## Versions

**secure_getenv** () first appeared in glibc 2.17.

## Conforming To

**getenv** (): SVr4, POSIX.1-2001, 4.3BSD, C89, C99.

**secure_getenv** () is a GNU extension.

## Notes

The strings in the environment list are of the form *name=value* .

As typically implemented, **getenv** () returns a pointer to a string within the environment list. The caller must take care not to modify this string, since that would change the environment of the process.

The implementation of **getenv** () is not required to be reentrant. The string pointed to by the return value of **getenv** () may be statically allocated, and can be modified by a subsequent call to **getenv** (), **[putenv](https://linux.die.net/man/3/putenv)** (3), **[setenv](https://linux.die.net/man/3/setenv)** (3), or **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3).

The "secure execution" mode of **secure_getenv** () is controlled by the **AT_SECURE** flag contained in the auxiliary vector passed from the kernel to user space.

## See Also

**[clearenv](https://linux.die.net/man/3/clearenv)** (3), **[getauxval](https://linux.die.net/man/3/getauxval)** (3), **[putenv](https://linux.die.net/man/3/putenv)** (3), **[setenv](https://linux.die.net/man/3/setenv)** (3), **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[environ](https://linux.die.net/man/7/environ)** (7)

## Referenced By

**[environ](https://linux.die.net/man/5/environ)** (5), **[groff_diff](https://linux.die.net/man/7/groff_diff)** (7), **[mbkgetenv](https://linux.die.net/man/3/mbkgetenv)** (3), **[pmgetconfig](https://linux.die.net/man/3/pmgetconfig)** (3), **[sudo_plugin](https://linux.die.net/man/8/sudo_plugin)** (8), **[tzset](https://linux.die.net/man/3/tzset)** (3)