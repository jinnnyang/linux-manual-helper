---
title: "environ(7): user environment - Linux man page"
source: "https://linux.die.net/man/7/environ"
---

# environ(7) - Linux man page

## Name

environ - user environment

## Synopsis

```
extern char **environ;
```

## Description

The variable *environ* points to an array of pointers to strings called the "environment". The last pointer in this array has the value NULL. (This variable must be declared in the user program, but is declared in the header file *<[unistd.h](https://linux.die.net/include/unistd.h)>* in case the header files came from libc4 or libc5, and in case they came from glibc and **_GNU_SOURCE** was defined.) This array of strings is made available to the process by the ***[exec](https://linux.die.net/man/3/exec)** (3)* call that started the process.

By convention the strings in *environ* have the form " *name* **=** *value* ". Common examples are:

**USER**
: The name of the logged-in user (used by some BSD-derived programs).

**LOGNAME**
: The name of the logged-in user (used by some System-V derived programs).

**HOME**
: A user's login directory, set by ***[login](https://linux.die.net/man/1/login)** (1)* from the password file ***[passwd](https://linux.die.net/man/5/passwd)** (5)* .

**LANG**
: The name of a locale to use for locale categories when not overridden by **LC_ALL** or more specific environment variables like **LC_COLLATE** , **LC_CTYPE** , **LC_MESSAGES** , **LC_MONETARY** , **LC_NUMERIC** , **LC_TIME** , cf. ***[locale](https://linux.die.net/man/5/locale)** (5)* .

**PATH**
: The sequence of directory prefixes that ***[sh](https://linux.die.net/man/1/sh)** (1)* and many other programs apply in searching for a file known by an incomplete pathname. The prefixes are separated by aq **:** aq. (Similarly one has **CDPATH** used by some shells to find the target of a change directory command, **MANPATH** used by ***[man](https://linux.die.net/man/1/man)** (1)* to find manual pages, and so on)

**PWD**
: The current working directory. Set by some shells.

**SHELL**
: The pathname of the user's login shell.

**TERM**
: The terminal type for which output is to be prepared.

**PAGER**
: The user's preferred utility to display text files.

**EDITOR** / **VISUAL**
: The user's preferred utility to edit text files.

Further names may be placed in the environment by the *export* command and "name=value" in ***[sh](https://linux.die.net/man/1/sh)** (1)* , or by the *setenv* command if you use ***[csh](https://linux.die.net/man/1/csh)** (1)* . Arguments may also be placed in the environment at the point of an ***[exec](https://linux.die.net/man/3/exec)** (3)* . A C program can manipulate its environment using the functions ***[getenv](https://linux.die.net/man/3/getenv)** (3)* , ***[putenv](https://linux.die.net/man/3/putenv)** (3)* , ***[setenv](https://linux.die.net/man/3/setenv)** (3)* , and ***[unsetenv](https://linux.die.net/man/3/unsetenv)** (3)* .

Note that the behavior of many programs and library routines is influenced by the presence or value of certain environment variables. A random collection:

The variables **LANG** , **LANGUAGE** , **NLSPATH** , **LOCPATH** , **LC_ALL** , **LC_MESSAGES** , etc. influence locale handling, cf. ***[locale](https://linux.die.net/man/5/locale)** (5)* .

**TMPDIR** influences the path prefix of names created by ***[tmpnam](https://linux.die.net/man/3/tmpnam)** (3)* and other routines, the temporary directory used by ***[sort](https://linux.die.net/man/1/sort)** (1)* and other programs, etc.

**LD_LIBRARY_PATH** , **LD_PRELOAD** and other LD_* variables influence the behavior of the dynamic loader/linker.

**POSIXLY_CORRECT** makes certain programs and library routines follow the prescriptions of POSIX.

The behavior of ***[malloc](https://linux.die.net/man/3/malloc)** (3)* is influenced by **MALLOC_*** variables.

The variable **HOSTALIASES** gives the name of a file containing aliases to be used with ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)* .

**TZ** and **TZDIR** give timezone information used by ***[tzset](https://linux.die.net/man/3/tzset)** (3)* and through that by functions like ***[ctime](https://linux.die.net/man/3/ctime)** (3)* , ***[localtime](https://linux.die.net/man/3/localtime)** (3)* , ***[mktime](https://linux.die.net/man/3/mktime)** (3)* , ***[strftime](https://linux.die.net/man/3/strftime)** (3)* . See also ***[tzselect](https://linux.die.net/man/8/tzselect)** (8)* .

**TERMCAP** gives information on how to address a given terminal (or gives the name of a file containing such information).

**COLUMNS** and **LINES** tell applications about the window size, possibly overriding the actual size.

**PRINTER** or **LPDEST** may specify the desired printer to use. See ***lpr** (1)* .

Etc.

## Bugs

Clearly there is a security risk here. Many a system command has been tricked into mischief by a user who specified unusual values for **IFS** or **LD_LIBRARY_PATH** .

There is also the risk of name space pollution. Programs like *make* and *autoconf* allow overriding of default utility names from the environment with similarly named variables in all caps. Thus one uses **CC** to select the desired C compiler (and similarly **MAKE** , **AR** , **AS** , **FC** , **LD** , **LEX** , **RM** , **YACC** , etc.). However, in some traditional uses such an environment variable gives options for the program instead of a pathname. Thus, one has **MORE** , **LESS** , and **GZIP** . Such usage is considered mistaken, and to be avoided in new programs. The authors of *gzip* should consider renaming their option to **GZIP_OPT** .

## See Also

***[bash](https://linux.die.net/man/1/bash)** (1)* , ***[csh](https://linux.die.net/man/1/csh)** (1)* , ***[login](https://linux.die.net/man/1/login)** (1)* , ***[sh](https://linux.die.net/man/1/sh)** (1)* , ***[tcsh](https://linux.die.net/man/1/tcsh)** (1)* , ***[execve](https://linux.die.net/man/2/execve)** (2)* , ***[clearenv](https://linux.die.net/man/3/clearenv)** (3)* , ***[exec](https://linux.die.net/man/3/exec)** (3)* , ***[getenv](https://linux.die.net/man/3/getenv)** (3)* , ***[putenv](https://linux.die.net/man/3/putenv)** (3)* , ***[setenv](https://linux.die.net/man/3/setenv)** (3)* , ***[unsetenv](https://linux.die.net/man/3/unsetenv)** (3)* , ***[locale](https://linux.die.net/man/5/locale)** (5)*

## Referenced By

**[calife](https://linux.die.net/man/1/calife)** (1), **[dash](https://linux.die.net/man/1/dash)** (1), **[getnetpath](https://linux.die.net/man/3/getnetpath)** (3), **[gsissh_config](https://linux.die.net/man/5/gsissh_config)** (5), **[gsisshd_config](https://linux.die.net/man/5/gsisshd_config)** (5), **[intro](https://linux.die.net/man/3/intro)** (3), **[klogind](https://linux.die.net/man/8/klogind)** (8), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lynx](https://linux.die.net/man/1/lynx)** (1), **[mksh](https://linux.die.net/man/1/mksh)** (1), **[rlogind](https://linux.die.net/man/8/rlogind)** (8), **[ssh_config](https://linux.die.net/man/5/ssh_config)** (5), **[sshd_config](https://linux.die.net/man/5/sshd_config)** (5), **[tset](https://linux.die.net/man/1/tset)** (1)