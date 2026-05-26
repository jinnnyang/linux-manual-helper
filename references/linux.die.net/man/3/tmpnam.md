---
title: "tmpnam(3): create name for temporary file - Linux man page"
source: "https://linux.die.net/man/3/tmpnam"
---

# tmpnam(3) - Linux man page

## Name

tmpnam, tmpnam_r - create a name for a temporary file

## Synopsis

```
#include <stdio.h>

char *tmpnam(char *  s  );
```

## Description

The **tmpnam** () function returns a pointer to a string that is a valid filename, and such that a file with this name did not exist at some point in time, so that naive programmers may think it a suitable name for a temporary file. If the argument *s* is NULL this name is generated in an internal static buffer and may be overwritten by the next call to **tmpnam** (). If *s* is not NULL, the name is copied to the character array (of length at least *L_tmpnam* ) pointed to by *s* and the value *s* is returned in case of success.

The pathname that is created, has a directory prefix *P_tmpdir* . (Both *L_tmpnam* and *P_tmpdir* are defined in *<[stdio.h](https://linux.die.net/include/stdio.h)>* , just like the **TMP_MAX** mentioned below.)

## Return Value

The **tmpnam** () function returns a pointer to a unique temporary filename, or NULL if a unique name cannot be generated.

## Errors

No errors are defined.

## Conforming To

SVr4, 4.3BSD, C89, C99, POSIX.1-2001. POSIX.1-2008 marks **tmpnam** () as obsolete.

## Notes

The **tmpnam** () function generates a different string each time it is called, up to **TMP_MAX** times. If it is called more than **TMP_MAX** times, the behavior is implementation defined.

Although **tmpnam** () generates names that are difficult to guess, it is nevertheless possible that between the time that **tmpnam** () returns a pathname, and the time that the program opens it, another program might create that pathname using **[open](https://linux.die.net/man/2/open)** (2), or create it as a symbolic link. This can lead to security holes. To avoid such possibilities, use the **[open](https://linux.die.net/man/2/open)** (2) **O_EXCL** flag to open the pathname. Or better yet, use **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3) or **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3).

Portable applications that use threads cannot call **tmpnam** () with a NULL argument if either **_POSIX_THREADS** or **_POSIX_THREAD_SAFE_FUNCTIONS** is defined.

A POSIX draft proposed to use a function **tmpnam_r** () defined by

```
char *
tmpnam_r(char *s)
{
    return s ?  tmpnam (s) : NULL;
}
```

apparently as a warning not to use NULL. A few systems implement it. To get a glibc prototype for this function from *<[stdio.h](https://linux.die.net/include/stdio.h)>* , define **_SVID_SOURCE** or **_BSD_SOURCE** (before including *any* header file).

## Bugs

Never use this function. Use **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3) or **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3) instead.

## See Also

**[mkstemp](https://linux.die.net/man/3/mkstemp)** (3), **[mktemp](https://linux.die.net/man/3/mktemp)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3)

## Referenced By

**[environ](https://linux.die.net/man/5/environ)** (5), **[environ](https://linux.die.net/man/7/environ)** (7), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_tmpnam](https://linux.die.net/man/3/explain_tmpnam)** (3), **[explain_tmpnam_or_die](https://linux.die.net/man/3/explain_tmpnam_or_die)** (3), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3), **[pmprintf](https://linux.die.net/man/3/pmprintf)** (3)