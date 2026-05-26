---
title: "fnmatch(3): match filename/pathname - Linux man page"
source: "https://linux.die.net/man/3/fnmatch"
---

# fnmatch(3) - Linux man page

## Name

fnmatch - match filename or pathname

## Synopsis

```
#include <fnmatch.h>
int fnmatch(const char *pattern, const char *string, int flags);
```

## Description

The **fnmatch** () function checks whether the *string* argument matches the *pattern* argument, which is a shell wildcard pattern.

The *flags* argument modifies the behavior; it is the bitwise OR of zero or more of the following flags:

**FNM_NOESCAPE**
: If this flag is set, treat backslash as an ordinary character, instead of an escape character.

**FNM_PATHNAME**
: If this flag is set, match a slash in *string* only with a slash in *pattern* and not by an asterisk (*) or a question mark (?) metacharacter, nor by a bracket expression ([]) containing a slash.

**FNM_PERIOD**
: If this flag is set, a leading period in *string* has to be matched exactly by a period in *pattern* . A period is considered to be leading if it is the first character in *string* , or if both **FNM_PATHNAME** is set and the period immediately follows a slash.

**FNM_FILE_NAME**
: This is a GNU synonym for **FNM_PATHNAME** .

**FNM_LEADING_DIR**
: If this flag (a GNU extension) is set, the pattern is considered to be matched if it matches an initial segment of *string* which is followed by a slash. This flag is mainly for the internal use of glibc and is only implemented in certain cases.

**FNM_CASEFOLD**
: If this flag (a GNU extension) is set, the pattern is matched case-insensitively.

## Return Value

Zero if *string* matches *pattern* , **FNM_NOMATCH** if there is no match or another nonzero value if there is an error.

## Conforming to

POSIX.2. The **FNM_FILE_NAME** , **FNM_LEADING_DIR** , and **FNM_CASEFOLD** flags are GNU extensions.

## See Also

***[sh](https://linux.die.net/man/1/sh)** (1)* , ***[glob](https://linux.die.net/man/3/glob)** (3)* , ***[scandir](https://linux.die.net/man/3/scandir)** (3)* , ***[wordexp](https://linux.die.net/man/3/wordexp)** (3)* , ***[glob](https://linux.die.net/man/7/glob)** (7)*

## Referenced By

**[collectd.conf](https://linux.die.net/man/5/collectd.conf)** (5), **[find](https://linux.die.net/man/1/find)** (1), **[git-for-each-ref](https://linux.die.net/man/1/git-for-each-ref)** (1), **[gitignore](https://linux.die.net/man/5/gitignore)** (5), **[globus-rls-admin](https://linux.die.net/man/8/globus-rls-admin)** (8), **[init](https://linux.die.net/man/5/init)** (5), **[netplugd](https://linux.die.net/man/8/netplugd)** (8), **[pax](https://linux.die.net/man/1/pax)** (1), **[recoll.conf](https://linux.die.net/man/5/recoll.conf)** (5), **[sudoers](https://linux.die.net/man/5/sudoers)** (5), **[tmux](https://linux.die.net/man/1/tmux)** (1), **[uwildmat](https://linux.die.net/man/3/uwildmat)** (3), **[zzip_disk_findnext](https://linux.die.net/man/3/zzip_disk_findnext)** (3), **[zzip_entry_free](https://linux.die.net/man/3/zzip_entry_free)** (3)