---
title: "mkstemp(3): create unique temporary file - Linux man page"
source: "https://linux.die.net/man/3/mkstemp"
---

# mkstemp(3) - Linux man page

## Name

mkstemp, mkostemp, mkstemps, mkostemps - create a unique temporary file

## Synopsis

```
#include <stdlib.h>

int mkstemp(char *  template  );

int mkostemp(char *  template  , int   flags  );

int mkstemps(char *  template  , int   suffixlen  );

int mkostemps(char *  template  , int   suffixlen  , int   flags  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**mkstemp** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.12: */ _POSIX_C_SOURCE >= 200112L

**mkostemp** (): _GNU_SOURCE **  
mkstemps** (): _BSD_SOURCE || _SVID_SOURCE **  
mkostemps** (): _GNU_SOURCE

## Description

The **mkstemp** () function generates a unique temporary filename from *template* , creates and opens the file, and returns an open file descriptor for the file.

The last six characters of *template* must be "XXXXXX" and these are replaced with a string that makes the filename unique. Since it will be modified, *template* must not be a string constant, but should be declared as a character array.

The file is created with permissions 0600, that is, read plus write for owner only. The returned file descriptor provides both read and write access to the file. The file is opened with the **[open](https://linux.die.net/man/2/open)** (2) **O_EXCL** flag, guaranteeing that the caller is the process that creates the file.

The **mkostemp** () function is like **mkstemp** (), with the difference that flags as for **[open](https://linux.die.net/man/2/open)** (2) may be specified in *flags* (e.g., **O_APPEND** , **O_SYNC** ).

The **mkstemps** () function is like **mkstemp** (), except that the string in *template* contains a suffix of *suffixlen* characters. Thus, *template* is of the form *prefixXXXXXXsuffix* , and the string XXXXXX is modified as for **mkstemp** ().

The **mkostemps** () function is to **mkstemps** () as **mkostemp** () is to **mkstemp** ().

## Return Value

On success, these functions return the file descriptor of the temporary file. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EEXIST**

Could not create a unique temporary filename. Now the contents of *template* are undefined.

**EINVAL**

For **mkstemp** () and **mkostemp** (): The last six characters of *template* were not XXXXXX; now *template* is unchanged.
For **mkstemps** () and **mkostemps** (): *template* is less than *(6 + suffixlen)* characters long, or the last 6 characters before the suffix in *template* were not XXXXXX.
These functions may also fail with any of the errors described for **[open](https://linux.die.net/man/2/open)** (2).

## Versions

**mkostemp** () is available since glibc 2.7. **mkstemps** () and **mkostemps** () are available since glibc 2.11.

## Conforming To

**mkstemp** (): 4.3BSD, POSIX.1-2001.

**mkstemps** (): unstandardized, but appears on several other systems.

**mkostemp** () and **mkostemps** (): are glibc extensions.

## Notes

In glibc versions 2.06 and earlier, the file is created with permissions 0666, that is, read and write for all users. This old behavior may be a security risk, especially since other UNIX flavors use 0600, and somebody might overlook this detail when porting programs. POSIX.1-2008 adds a requirement that the file be created with mode 0600.

More generally, the POSIX specification of **mkstemp** () does not say anything about file modes, so the application should make sure its file mode creation mask (see **[umask](https://linux.die.net/man/2/umask)** (2)) is set appropriately before calling **mkstemp** () (and **mkostemp** ()).

The prototype for **mktemp** () is in *<[unistd.h](https://linux.die.net/include/unistd.h)>* for libc4, libc5, glibc1; glibc2 follows POSIX.1 and has the prototype in *<[stdlib.h](https://linux.die.net/include/stdlib.h)>* .

## See Also

**[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3), **[mktemp](https://linux.die.net/man/3/mktemp)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3), **[tmpnam](https://linux.die.net/man/3/tmpnam)** (3)

## Referenced By

**[bmake](https://linux.die.net/man/1/bmake)** (1), **[calcurse](https://linux.die.net/man/1/calcurse)** (1), **[dkim-filter.conf](https://linux.die.net/man/5/dkim-filter.conf)** (5), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_mkstemp](https://linux.die.net/man/3/explain_mkstemp)** (3), **[explain_mkstemp_or_die](https://linux.die.net/man/3/explain_mkstemp_or_die)** (3), **[getpid](https://linux.die.net/man/2/getpid)** (2), **[mktemp](https://linux.die.net/man/1/mktemp)** (1), **[opendkim.conf](https://linux.die.net/man/5/opendkim.conf)** (5), **[pam_krb5_storetmp](https://linux.die.net/man/8/pam_krb5_storetmp)** (8), **[sssd-krb5](https://linux.die.net/man/5/sssd-krb5)** (5), **[svsem](https://linux.die.net/man/3/svsem)** (3), **[vrb_init](https://linux.die.net/man/3/vrb_init)** (3), **[vrb_init_opt](https://linux.die.net/man/3/vrb_init_opt)** (3), **[vrb_new](https://linux.die.net/man/3/vrb_new)** (3), **[vrb_new_opt](https://linux.die.net/man/3/vrb_new_opt)** (3)