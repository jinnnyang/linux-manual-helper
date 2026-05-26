---
title: "feature_test_macros(7): feature test macros - Linux man page"
source: "https://linux.die.net/man/7/feature_test_macros"
---

# feature_test_macros(7) - Linux man page

## Name

feature_test_macros - feature test macros

## Synopsis

```
#include <features.h>
```

## Description

Feature test macros allow the programmer to control the definitions that are exposed by system header files when a program is compiled.

**NOTE:** In order to be effective, a feature test macro *must be defined before including any header files* . This can be done either in the compilation command ( *cc -DMACRO=value* ) or by defining the macro within the source code before including any headers.

Some feature test macros are useful for creating portable applications, by preventing nonstandard definitions from being exposed. Other macros can be used to expose nonstandard definitions that are not exposed by default. The precise effects of each of the feature test macros described below can be ascertained by inspecting the *<[features.h](https://linux.die.net/include/features.h)>* header file.

**Specification of feature test macro requirements in manual pages**

When a function requires that a feature test macro is defined, the manual page SYNOPSIS typically includes a note of the following form (this example from the **[acct](https://linux.die.net/man/2/acct)** (2) manual page):
: 
  **#include <[unistd.h](https://linux.die.net/include/unistd.h)>**
  
  **int acct(const char *** *filename* **);**
  
  ```
  Feature Test Macro Requirements for glibc (see
   feature_test_macros (7)):
  ```
  
  **acct** (): _BSD_SOURCE || (_XOPEN_SOURCE && _XOPEN_SOURCE < 500)

The **||** means that in order to obtain the declaration of **[acct](https://linux.die.net/man/2/acct)** (2) from *<[unistd.h](https://linux.die.net/include/unistd.h)>* , *either* of the following macro definitions must be made before including any header files:
: 
  ```
  #define _BSD_SOURCE
  #define _XOPEN_SOURCE        /* or any value < 500 */
  ```

Alternatively, equivalent definitions can be included in the compilation command:
: 
  ```
  cc -D_BSD_SOURCE
  cc -D_XOPEN_SOURCE           # Or any value < 500
  ```

Note that, as described below, **some feature test macros are defined by default** , so that it may not always be necessary to explicitly specify the feature test **macro** (s) shown in the SYNOPSIS.

In a few cases, manual pages use a shorthand for expressing the feature test macro requirements (this example from **[readahead](https://linux.die.net/man/2/readahead)** (2)):
: 
  ```
  #define _GNU_SOURCE
  #include <fcntl.h>
  
  ssize_t readahead(int   fd  , off64_t *  offset  , size_t   count  );
  ```

This format is employed in cases where only a single feature test macro can be used to expose the function declaration, and that macro is not defined by default.

**Feature test macros understood by glibc**

The following paragraphs explain how feature test macros are handled in Linux glibc 2. *x* , *x* > 0.

Linux glibc understands the following feature test macros:
**__STRICT_ANSI__**
: ISO Standard C. This macro is implicitly defined by **[gcc](https://linux.die.net/man/1/gcc)** (1) when invoked with, for example, the *-std=c99* or *-ansi* flag.

**_POSIX_C_SOURCE**
: Defining this macro causes header files to expose definitions as follows:
: 
  • The value 1 exposes definitions conforming to POSIX.1-1990 and ISO C (1990).
  
  • The value 2 or greater additionally exposes definitions for POSIX.2-1992.
  
  • The value 199309L or greater additionally exposes definitions for POSIX.1b (real-time extensions).
  
  • The value 199506L or greater additionally exposes definitions for POSIX.1c (threads).
  
  • (Since glibc 2.3.3) The value 200112L or greater exposes definitions corresponding to the POSIX.1-2001 base specification (excluding the XSI extension).
  
  • (Since glibc 2.10) The value 200809L or greater exposes definitions corresponding to the POSIX.1-2008 base specification (excluding the XSI extension).

**_POSIX_SOURCE**
: Defining this obsolete macro with any value is equivalent to defining **_POSIX_C_SOURCE** with the value 1.

**_XOPEN_SOURCE**
: Defining this macro causes header files to expose definitions as follows:
: 
  • Defining with any value exposes definitions conforming to POSIX.1, POSIX.2, and XPG4.
  
  • The value 500 or greater additionally exposes definitions for SUSv2 (UNIX 98).
  
  • (Since glibc 2.2) The value 600 or greater additionally exposes definitions for SUSv3 (UNIX 03; i.e., the POSIX.1-2001 base specification plus the XSI extension) and C99 definitions.
  
  • (Since glibc 2.10) The value 700 or greater additionally exposes definitions for SUSv4 (i.e., the POSIX.1-2008 base specification plus the XSI extension).

**_XOPEN_SOURCE_EXTENDED**
: If this macro is defined, and **_XOPEN_SOURCE** is defined, then expose definitions corresponding to the XPG4v2 (SUSv1) UNIX extensions (UNIX 95). This macro is also implicitly defined if **_XOPEN_SOURCE** is defined with a value of 500 or more.

**_ISOC95_SOURCE**
: Exposes ISO C (1990) Amendment 1 definitions (also known as C95). This macro is recognized since glibc 2.12. The primary change in C95 was support for international character sets. The C95 changes were included in the subsequent C99 standard (in other words, **_ISOC99_SOURCE** implies **_ISOC95_SOURCE** ).

**_ISOC99_SOURCE**
: Exposes C99 extensions to ISO C (1990). This macro is recognized since glibc 2.1.3; earlier glibc 2.1.x versions recognized an equivalent macro named **_ISOC9X_SOURCE** (because the C99 standard had not then been finalized). Although the use of the latter macro is obsolete, glibc continues to recognize it for backward compatibility.

**_ISOC11_SOURCE**
: Exposes declarations consistent with the ISO C11 standard. This macro is recognized since glibc 2.16.

**_LARGEFILE64_SOURCE**
: Expose definitions for the alternative API specified by the LFS (Large File Summit) as a "transitional extension" to the Single UNIX Specification. (See The alternative API consists of a set of new objects (i.e., functions and types) whose names are suffixed with "64" (e.g., *off64_t* versus *off_t* , **lseek64** () versus **lseek** (), etc.). New programs should not employ this interface; instead *_FILE_OFFSET_BITS=64* should be employed.

**_FILE_OFFSET_BITS**
: Defining this macro with the value 64 automatically converts references to 32-bit functions and data types related to file I/O and file system operations into references to their 64-bit counterparts. This is useful for performing I/O on large files (> 2 Gigabytes) on 32-bit systems. (Defining this macro permits correctly written programs to use large files with only a recompilation being required.) 64-bit systems naturally permit file sizes greater than 2 Gigabytes, and on those systems this macro has no effect.

**_BSD_SOURCE**
: Defining this macro with any value causes header files to expose BSD-derived definitions. Defining this macro also causes BSD definitions to be preferred in some situations where standards conflict, unless one or more of **_SVID_SOURCE** , **_POSIX_SOURCE** , **_POSIX_C_SOURCE** , **_XOPEN_SOURCE** , **_XOPEN_SOURCE_EXTENDED** , or **_GNU_SOURCE** is defined, in which case BSD definitions are disfavored.

**_SVID_SOURCE**
: Defining this macro with any value causes header files to expose System V-derived definitions. (SVID == System V Interface Definition; see **[standards](https://linux.die.net/man/7/standards)** (7).)

**_ATFILE_SOURCE** (since glibc 2.4)
: Defining this macro with any value causes header files to expose declarations of a range of functions with the suffix "at"; see **[openat](https://linux.die.net/man/2/openat)** (2). Since glibc 2.10, this macro is also implicitly defined if **_POSIX_C_SOURCE** is defined with a value greater than or equal to 200809L.

**_GNU_SOURCE**
: Defining this macro (with any value) is equivalent to defining **_BSD_SOURCE** , **_SVID_SOURCE** , **_ATFILE_SOURCE** , **_LARGEFILE64_SOURCE** , **_ISOC99_SOURCE** , **_XOPEN_SOURCE_EXTENDED** , **_POSIX_SOURCE** , **_POSIX_C_SOURCE** with the value 200809L (200112L in glibc versions before 2.10; 199506L in glibc versions before 2.5; 199309L in glibc versions before 2.1) and **_XOPEN_SOURCE** with the value 700 (600 in glibc versions before 2.10; 500 in glibc versions before 2.2). In addition, various GNU-specific extensions are also exposed. Where standards conflict, BSD definitions are disfavored.

**_REENTRANT**
: Defining this macro exposes definitions of certain reentrant functions. For multithreaded programs, use *cc -pthread* instead.

**_THREAD_SAFE**
: Synonym for **_REENTRANT** , provided for compatibility with some other implementations.

**_FORTIFY_SOURCE** (since glibc 2.3.4)
: Defining this macro causes some lightweight checks to be performed to detect some buffer overflow errors when employing various string and memory manipulation functions. Not all buffer overflows are detected, just some common cases. In the current implementation checks are added for calls to **[memcpy](https://linux.die.net/man/3/memcpy)** (3), **[mempcpy](https://linux.die.net/man/3/mempcpy)** (3), **[memmove](https://linux.die.net/man/3/memmove)** (3), **[memset](https://linux.die.net/man/3/memset)** (3), **[stpcpy](https://linux.die.net/man/3/stpcpy)** (3), **[strcpy](https://linux.die.net/man/3/strcpy)** (3), **[strncpy](https://linux.die.net/man/3/strncpy)** (3), **[strcat](https://linux.die.net/man/3/strcat)** (3), **[strncat](https://linux.die.net/man/3/strncat)** (3), **[sprintf](https://linux.die.net/man/3/sprintf)** (3), **[snprintf](https://linux.die.net/man/3/snprintf)** (3), **[vsprintf](https://linux.die.net/man/3/vsprintf)** (3), **[vsnprintf](https://linux.die.net/man/3/vsnprintf)** (3), and **[gets](https://linux.die.net/man/3/gets)** (3). If **_FORTIFY_SOURCE** is set to 1, with compiler optimization level 1 ( *gcc -O1* ) and above, checks that shouldn't change the behavior of conforming programs are performed. With **_FORTIFY_SOURCE** set to 2 some more checking is added, but some conforming programs might fail. Some of the checks can be performed at compile time, and result in compiler warnings; other checks take place at run time, and result in a run-time error if the check fails. Use of this macro requires compiler support, available with **[gcc](https://linux.die.net/man/1/gcc)** (1) since version 4.0.

**Default definitions, implicit definitions, and combining definitions**

If no feature test macros are explicitly defined, then the following feature test macros are defined by default: **_BSD_SOURCE** , **_SVID_SOURCE** , **_POSIX_SOURCE** , and **_POSIX_C_SOURCE** =200809L (200112L in glibc versions before 2.10; 199506L in glibc versions before 2.4; 199309L in glibc versions before 2.1).

If any of **__STRICT_ANSI__** , **_ISOC99_SOURCE** , **_POSIX_SOURCE** , **_POSIX_C_SOURCE** , **_XOPEN_SOURCE** , **_XOPEN_SOURCE_EXTENDED** , **_BSD_SOURCE** , or **_SVID_SOURCE** is explicitly defined, then **_BSD_SOURCE** , and **_SVID_SOURCE** are not defined by default.

If **_POSIX_SOURCE** and **_POSIX_C_SOURCE** are not explicitly defined, and either **__STRICT_ANSI__** is not defined or **_XOPEN_SOURCE** is defined with a value of 500 or more, then
: 
  *
  
  **_POSIX_SOURCE** is defined with the value 1; and
  
  *
  
  **_POSIX_C_SOURCE** is defined with one of the following values:
: 
  • 2, if **XOPEN_SOURCE** is defined with a value less than 500;
  
  • 199506L, if **XOPEN_SOURCE** is defined with a value greater than or equal to 500 and less than 600; or
  
  • (since glibc 2.4) 200112L, if **XOPEN_SOURCE** is defined with a value greater than or equal to 600 and less than 700.
  
  • (Since glibc 2.10) 200809L, if **XOPEN_SOURCE** is defined with a value greater than or equal to 700.
  
  • Older versions of glibc do not know about the values 200112L and 200809L for **_POSIX_C_SOURCE** , and the setting of this macro will depend on the glibc version.
  
  • If **_XOPEN_SOURCE** is undefined, then the setting of **_POSIX_C_SOURCE** depends on the glibc version: 199506L, in glibc versions before 2.4; 200112L, in glibc 2.4 to 2.9; and 200809L, since glibc 2.10.

Multiple macros can be defined; the results are additive.

## Conforming To

POSIX.1 specifies **_POSIX_C_SOURCE** , **_POSIX_SOURCE** , and **_XOPEN_SOURCE** . **_XOPEN_SOURCE_EXTENDED** was specified by XPG4v2 (aka SUSv1).

**_FILE_OFFSET_BITS** is not specified by any standard, but is employed on some other implementations.

**_BSD_SOURCE** , **_SVID_SOURCE** , **_ATFILE_SOURCE** , **_GNU_SOURCE** , **_FORTIFY_SOURCE** , **_REENTRANT** , and **_THREAD_SAFE** are specific to Linux (glibc).

## Notes

*<[features.h](https://linux.die.net/include/features.h)>* is a Linux/glibc-specific header file. Other systems have an analogous file, but typically with a different name. This header file is automatically included by other header files as required: it is not necessary to explicitly include it in order to employ feature test macros.

According to which of the above feature test macros are defined, *<[features.h](https://linux.die.net/include/features.h)>* internally defines various other macros that are checked by other glibc header files. These macros have names prefixed by two underscores (e.g., **__USE_MISC** ). Programs should *never* define these macros directly: instead, the appropriate feature test **macro** (s) from the list above should be employed.

## Example

The program below can be used to explore how the various feature test macros are set depending on the glibc version and what feature test macros are explicitly set. The following shell session, on a system with glibc 2.10, shows some examples of what we would see:

: 
  ```
  $  cc ftm.c
   $  ./a.out
   _POSIX_SOURCE defined
  _POSIX_C_SOURCE defined: 200809L
  _BSD_SOURCE defined
  _SVID_SOURCE defined
  _ATFILE_SOURCE defined
  $  cc -D_XOPEN_SOURCE=500 ftm.c
   $  ./a.out
   _POSIX_SOURCE defined
  _POSIX_C_SOURCE defined: 199506L
  _XOPEN_SOURCE defined: 500
  $  cc -D_GNU_SOURCE ftm.c
   $  ./a.out
   _POSIX_SOURCE defined
  _POSIX_C_SOURCE defined: 200809L
  _ISOC99_SOURCE defined
  _XOPEN_SOURCE defined: 700
  _XOPEN_SOURCE_EXTENDED defined
  _LARGEFILE64_SOURCE defined
  _BSD_SOURCE defined
  _SVID_SOURCE defined
  _ATFILE_SOURCE defined
  _GNU_SOURCE defined
  ```

**Program source**

```
/* ftm.c */

#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
#ifdef _POSIX_SOURCE
    printf("_POSIX_SOURCE defined\n");
#endif

#ifdef _POSIX_C_SOURCE
    printf("_POSIX_C_SOURCE defined: %ldL\n", (long) _POSIX_C_SOURCE);
#endif

#ifdef _ISOC99_SOURCE
    printf("_ISOC99_SOURCE defined\n");
#endif

#ifdef _XOPEN_SOURCE
    printf("_XOPEN_SOURCE defined: %d\n", _XOPEN_SOURCE);
#endif

#ifdef _XOPEN_SOURCE_EXTENDED
    printf("_XOPEN_SOURCE_EXTENDED defined\n");
#endif

#ifdef _LARGEFILE64_SOURCE
    printf("_LARGEFILE64_SOURCE defined\n");
#endif

#ifdef _FILE_OFFSET_BITS
    printf("_FILE_OFFSET_BITS defined: %d\n", _FILE_OFFSET_BITS);
#endif

#ifdef _BSD_SOURCE
    printf("_BSD_SOURCE defined\n");
#endif

#ifdef _SVID_SOURCE
    printf("_SVID_SOURCE defined\n");
#endif

#ifdef _ATFILE_SOURCE
    printf("_ATFILE_SOURCE defined\n");
#endif

#ifdef _GNU_SOURCE
    printf("_GNU_SOURCE defined\n");
#endif

#ifdef _REENTRANT
    printf("_REENTRANT defined\n");
#endif

#ifdef _THREAD_SAFE
    printf("_THREAD_SAFE defined\n");
#endif

#ifdef _FORTIFY_SOURCE
    printf("_FORTIFY_SOURCE defined\n");
#endif

   exit(EXIT_SUCCESS);
}
```

## See Also

**[libc](https://linux.die.net/man/7/libc)** (7), **[standards](https://linux.die.net/man/7/standards)** (7)

The section "Feature Test Macros" under *info libc* .

*[/usr/include/features.h](https://linux.die.net/include/features.h)*

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[acos](https://linux.die.net/man/3/acos)** (3), **[acosh](https://linux.die.net/man/3/acosh)** (3), **[addseverity](https://linux.die.net/man/3/addseverity)** (3), **[adjtime](https://linux.die.net/man/3/adjtime)** (3), **[aio_init](https://linux.die.net/man/3/aio_init)** (3), **[asin](https://linux.die.net/man/3/asin)** (3), **[asinh](https://linux.die.net/man/3/asinh)** (3), **[asprintf](https://linux.die.net/man/3/asprintf)** (3), **[assert_perror](https://linux.die.net/man/3/assert_perror)** (3), **[atan](https://linux.die.net/man/3/atan)** (3), **[atan2](https://linux.die.net/man/3/atan2)** (3), **[atanh](https://linux.die.net/man/3/atanh)** (3), **[atol](https://linux.die.net/man/3/atol)** (3), **[bsd_signal](https://linux.die.net/man/3/bsd_signal)** (3), **[canonicalize_file_name](https://linux.die.net/man/3/canonicalize_file_name)** (3), **[cbrt](https://linux.die.net/man/3/cbrt)** (3), **[ceil](https://linux.die.net/man/3/ceil)** (3), **[cfree](https://linux.die.net/man/3/cfree)** (3), **[chdir](https://linux.die.net/man/2/chdir)** (2), **[chmod](https://linux.die.net/man/2/chmod)** (2), **[chown](https://linux.die.net/man/2/chown)** (2), **[chroot](https://linux.die.net/man/2/chroot)** (2), **[clearenv](https://linux.die.net/man/3/clearenv)** (3), **[clock_getcpuclockid](https://linux.die.net/man/3/clock_getcpuclockid)** (3), **[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2), **[clock_nanosleep](https://linux.die.net/man/2/clock_nanosleep)** (2), **[clog10](https://linux.die.net/man/3/clog10)** (3), **[clone](https://linux.die.net/man/2/clone)** (2), **[confstr](https://linux.die.net/man/3/confstr)** (3), **[copysign](https://linux.die.net/man/3/copysign)** (3), **[cos](https://linux.die.net/man/3/cos)** (3), **[cosh](https://linux.die.net/man/3/cosh)** (3), **[cpu_set](https://linux.die.net/man/3/cpu_set)** (3), **[crypt](https://linux.die.net/man/3/crypt)** (3), **[ctermid](https://linux.die.net/man/3/ctermid)** (3), **[daemon](https://linux.die.net/man/3/daemon)** (3), **[dirfd](https://linux.die.net/man/3/dirfd)** (3), **[dirname](https://linux.die.net/man/3/dirname)** (3), **[dl_iterate_phdr](https://linux.die.net/man/3/dl_iterate_phdr)** (3), **[dlopen](https://linux.die.net/man/3/dlopen)** (3), **[dprintf](https://linux.die.net/man/3/dprintf)** (3), **[drand48](https://linux.die.net/man/3/drand48)** (3), **[drand48_r](https://linux.die.net/man/3/drand48_r)** (3), **[dup2](https://linux.die.net/man/2/dup2)** (2), **[dysize](https://linux.die.net/man/3/dysize)** (3), **[ecvt_r](https://linux.die.net/man/3/ecvt_r)** (3), **[encrypt](https://linux.die.net/man/3/encrypt)** (3), **[endian](https://linux.die.net/man/3/endian)** (3), **[erf](https://linux.die.net/man/3/erf)** (3), **[erfc](https://linux.die.net/man/3/erfc)** (3), **[euidaccess](https://linux.die.net/man/3/euidaccess)** (3), **[exec](https://linux.die.net/man/3/exec)** (3), **[exit](https://linux.die.net/man/2/exit)** (2), **[exp](https://linux.die.net/man/3/exp)** (3), **[exp10](https://linux.die.net/man/3/exp10)** (3), **[exp2](https://linux.die.net/man/3/exp2)** (3), **[expm1](https://linux.die.net/man/3/expm1)** (3), **[fabs](https://linux.die.net/man/3/fabs)** (3), **[faccessat](https://linux.die.net/man/2/faccessat)** (2), **[fallocate](https://linux.die.net/man/2/fallocate)** (2), **[fchmodat](https://linux.die.net/man/2/fchmodat)** (2), **[fchownat](https://linux.die.net/man/2/fchownat)** (2), **[fcloseall](https://linux.die.net/man/3/fcloseall)** (3), **[fcntl](https://linux.die.net/man/2/fcntl)** (2), **[fcvt](https://linux.die.net/man/3/fcvt)** (3), **[fdiml](https://linux.die.net/man/3/fdiml)** (3), **[fenv](https://linux.die.net/man/3/fenv)** (3), **[ferror](https://linux.die.net/man/3/ferror)** (3), **[fexecve](https://linux.die.net/man/3/fexecve)** (3), **[ffs](https://linux.die.net/man/3/ffs)** (3), **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[fgetgrent_r](https://linux.die.net/man/3/fgetgrent_r)** (3), **[fgetpwent](https://linux.die.net/man/3/fgetpwent)** (3), **[fgetpwent_r](https://linux.die.net/man/3/fgetpwent_r)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[finite](https://linux.die.net/man/3/finite)** (3), **[flockfile](https://linux.die.net/man/3/flockfile)** (3), **[floor](https://linux.die.net/man/3/floor)** (3), **[fmal](https://linux.die.net/man/3/fmal)** (3), **[fmax](https://linux.die.net/man/3/fmax)** (3), **[fmemopen](https://linux.die.net/man/3/fmemopen)** (3), **[fmin](https://linux.die.net/man/3/fmin)** (3), **[fmod](https://linux.die.net/man/3/fmod)** (3), **[fopen](https://linux.die.net/man/3/fopen)** (3), **[fopencookie](https://linux.die.net/man/3/fopencookie)** (3), **[frexp](https://linux.die.net/man/3/frexp)** (3), **[fstatat](https://linux.die.net/man/2/fstatat)** (2), **[fsync](https://linux.die.net/man/2/fsync)** (2), **[ftw](https://linux.die.net/man/3/ftw)** (3), **[futimes](https://linux.die.net/man/3/futimes)** (3), **[futimesat](https://linux.die.net/man/2/futimesat)** (2), **[fwide](https://linux.die.net/man/3/fwide)** (3), **[fwprintf](https://linux.die.net/man/3/fwprintf)** (3), **[gamma](https://linux.die.net/man/3/gamma)** (3), **[gcvt](https://linux.die.net/man/3/gcvt)** (3), **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getaddrinfo_a](https://linux.die.net/man/3/getaddrinfo_a)** (3), **[getcwd](https://linux.die.net/man/2/getcwd)** (2), **[getdate](https://linux.die.net/man/3/getdate)** (3), **[getdirentries](https://linux.die.net/man/3/getdirentries)** (3), **[getdtablesize](https://linux.die.net/man/2/getdtablesize)** (2), **[getdtablesize](https://linux.die.net/man/3/getdtablesize)** (3), **[getenv](https://linux.die.net/man/3/getenv)** (3), **[getgrent](https://linux.die.net/man/3/getgrent)** (3), **[getgrnam](https://linux.die.net/man/3/getgrnam)** (3), **[getgrouplist](https://linux.die.net/man/3/getgrouplist)** (3), **[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3), **[gethostname](https://linux.die.net/man/2/gethostname)** (2), **[getline](https://linux.die.net/man/3/getline)** (3), **[getloadavg](https://linux.die.net/man/3/getloadavg)** (3), **[getlogin_r](https://linux.die.net/man/3/getlogin_r)** (3), **[getmntent](https://linux.die.net/man/3/getmntent)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[getnetent_r](https://linux.die.net/man/3/getnetent_r)** (3), **[getnetgrent](https://linux.die.net/man/3/getnetgrent)** (3), **[getopt](https://linux.die.net/man/3/getopt)** (3), **[getpagesize](https://linux.die.net/man/2/getpagesize)** (2), **[getpass](https://linux.die.net/man/3/getpass)** (3), **[getprotoent_r](https://linux.die.net/man/3/getprotoent_r)** (3), **[getpt](https://linux.die.net/man/3/getpt)** (3), **[getpw](https://linux.die.net/man/3/getpw)** (3), **[getpwent](https://linux.die.net/man/3/getpwent)** (3), **[getpwnam](https://linux.die.net/man/3/getpwnam)** (3), **[getresuid](https://linux.die.net/man/2/getresuid)** (2), **[getrlimit](https://linux.die.net/man/2/getrlimit)** (2), **[getrpcent_r](https://linux.die.net/man/3/getrpcent_r)** (3), **[getservbyname_r](https://linux.die.net/man/3/getservbyname_r)** (3), **[getsid](https://linux.die.net/man/2/getsid)** (2), **[getspnam](https://linux.die.net/man/3/getspnam)** (3), **[getsubopt](https://linux.die.net/man/3/getsubopt)** (3), **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2), **[getumask](https://linux.die.net/man/3/getumask)** (3), **[getusershell](https://linux.die.net/man/3/getusershell)** (3), **[getutent](https://linux.die.net/man/3/getutent)** (3), **[getutmp](https://linux.die.net/man/3/getutmp)** (3), **[grantpt](https://linux.die.net/man/3/grantpt)** (3), **[hsearch](https://linux.die.net/man/3/hsearch)** (3), **[hypot](https://linux.die.net/man/3/hypot)** (3), **[ilogb](https://linux.die.net/man/3/ilogb)** (3), **[imaxabs](https://linux.die.net/man/3/imaxabs)** (3), **[imaxdiv](https://linux.die.net/man/3/imaxdiv)** (3), **[inet_addr](https://linux.die.net/man/3/inet_addr)** (3), **[infinity](https://linux.die.net/man/3/infinity)** (3), **[initgroups](https://linux.die.net/man/3/initgroups)** (3), **[intro](https://linux.die.net/man/2/intro)** (2), **[intro](https://linux.die.net/man/3/intro)** (3), **[isgreater](https://linux.die.net/man/3/isgreater)** (3), **[isnan](https://linux.die.net/man/3/isnan)** (3), **[isprint](https://linux.die.net/man/3/isprint)** (3), **[iswblank](https://linux.die.net/man/3/iswblank)** (3), **[j0](https://linux.die.net/man/3/j0)** (3), **[kill](https://linux.die.net/man/2/kill)** (2), **[killpg](https://linux.die.net/man/2/killpg)** (2), **[l64a](https://linux.die.net/man/3/l64a)** (3), **[ldexp](https://linux.die.net/man/3/ldexp)** (3), **[linkat](https://linux.die.net/man/2/linkat)** (2), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[lockf](https://linux.die.net/man/3/lockf)** (3), **[log](https://linux.die.net/man/3/log)** (3), **[log10](https://linux.die.net/man/3/log10)** (3), **[log1p](https://linux.die.net/man/3/log1p)** (3), **[log2](https://linux.die.net/man/3/log2)** (3), **[logb](https://linux.die.net/man/3/logb)** (3), **[longjmp](https://linux.die.net/man/3/longjmp)** (3), **[lrint](https://linux.die.net/man/3/lrint)** (3), **[lround](https://linux.die.net/man/3/lround)** (3), **[lseek64](https://linux.die.net/man/3/lseek64)** (3), **[madvise](https://linux.die.net/man/2/madvise)** (2), **[makedev](https://linux.die.net/man/3/makedev)** (3), **[man-pages](https://linux.die.net/man/7/man-pages)** (7), **[matherr](https://linux.die.net/man/3/matherr)** (3), **[mbsnrtowcs](https://linux.die.net/man/3/mbsnrtowcs)** (3), **[memchr](https://linux.die.net/man/3/memchr)** (3), **[memfrob](https://linux.die.net/man/3/memfrob)** (3), **[memmem](https://linux.die.net/man/3/memmem)** (3), **[mincore](https://linux.die.net/man/2/mincore)** (2), **[mkdirat](https://linux.die.net/man/2/mkdirat)** (2), **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3), **[mkfifoat](https://linux.die.net/man/3/mkfifoat)** (3), **[mknod](https://linux.die.net/man/2/mknod)** (2), **[mknodat](https://linux.die.net/man/2/mknodat)** (2), **[mkstemp](https://linux.die.net/man/3/mkstemp)** (3), **[mktemp](https://linux.die.net/man/3/mktemp)** (3), **[modf](https://linux.die.net/man/3/modf)** (3), **[mq_receive](https://linux.die.net/man/3/mq_receive)** (3), **[mq_send](https://linux.die.net/man/3/mq_send)** (3), **[mremap](https://linux.die.net/man/2/mremap)** (2), **[nan](https://linux.die.net/man/3/nan)** (3), **[nanosleep](https://linux.die.net/man/2/nanosleep)** (2), **[nexttowardl](https://linux.die.net/man/3/nexttowardl)** (3), **[nice](https://linux.die.net/man/2/nice)** (2), **[on_exit](https://linux.die.net/man/3/on_exit)** (3), **[open](https://linux.die.net/man/2/open)** (2), **[opendir](https://linux.die.net/man/3/opendir)** (3), **[perror](https://linux.die.net/man/3/perror)** (3), **[pipe](https://linux.die.net/man/2/pipe)** (2), **[poll](https://linux.die.net/man/2/poll)** (2), **[popen](https://linux.die.net/man/3/popen)** (3), **[posix_fadvise](https://linux.die.net/man/2/posix_fadvise)** (2), **[posix_fallocate](https://linux.die.net/man/3/posix_fallocate)** (3), **[posix_memalign](https://linux.die.net/man/3/posix_memalign)** (3), **[posix_openpt](https://linux.die.net/man/3/posix_openpt)** (3), **[pow](https://linux.die.net/man/3/pow)** (3), **[pow10l](https://linux.die.net/man/3/pow10l)** (3), **[pread](https://linux.die.net/man/2/pread)** (2), **[printf](https://linux.die.net/man/3/printf)** (3), **[profil](https://linux.die.net/man/3/profil)** (3), **[program_invocation_name](https://linux.die.net/man/3/program_invocation_name)** (3), **[psignal](https://linux.die.net/man/3/psignal)** (3), **[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3), **[pthread_attr_setstack](https://linux.die.net/man/3/pthread_attr_setstack)** (3), **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3), **[pthread_setaffinity_np](https://linux.die.net/man/3/pthread_setaffinity_np)** (3), **[pthread_setname_np](https://linux.die.net/man/3/pthread_setname_np)** (3), **[pthread_sigqueue](https://linux.die.net/man/3/pthread_sigqueue)** (3), **[pthread_tryjoin_np](https://linux.die.net/man/3/pthread_tryjoin_np)** (3), **[pthread_yield](https://linux.die.net/man/3/pthread_yield)** (3), **[ptsname](https://linux.die.net/man/3/ptsname)** (3), **[putenv](https://linux.die.net/man/3/putenv)** (3), **[putgrent](https://linux.die.net/man/3/putgrent)** (3), **[putpwent](https://linux.die.net/man/3/putpwent)** (3), **[putw](https://linux.die.net/man/3/putw)** (3), **[qfcvt](https://linux.die.net/man/3/qfcvt)** (3), **[qsort](https://linux.die.net/man/3/qsort)** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[random_r](https://linux.die.net/man/3/random_r)** (3), **[rcmd](https://linux.die.net/man/3/rcmd)** (3), **[readdir](https://linux.die.net/man/3/readdir)** (3), **[readlink](https://linux.die.net/man/2/readlink)** (2), **[readlinkat](https://linux.die.net/man/2/readlinkat)** (2), **[realpath](https://linux.die.net/man/3/realpath)** (3), **[remainder](https://linux.die.net/man/3/remainder)** (3), **[remap_file_pages](https://linux.die.net/man/2/remap_file_pages)** (2), **[remque](https://linux.die.net/man/3/remque)** (3), **[remquo](https://linux.die.net/man/3/remquo)** (3), **[renameat](https://linux.die.net/man/2/renameat)** (2), **[rexec](https://linux.die.net/man/3/rexec)** (3), **[rint](https://linux.die.net/man/3/rint)** (3), **[round](https://linux.die.net/man/3/round)** (3), **[rpmatch](https://linux.die.net/man/3/rpmatch)** (3), **[rtld-audit](https://linux.die.net/man/7/rtld-audit)** (7), **[sbrk](https://linux.die.net/man/2/sbrk)** (2), **[scalb](https://linux.die.net/man/3/scalb)** (3), **[scalblnl](https://linux.die.net/man/3/scalblnl)** (3), **[scandir](https://linux.die.net/man/3/scandir)** (3), **[scandirat](https://linux.die.net/man/3/scandirat)** (3), **[scanf](https://linux.die.net/man/3/scanf)** (3), **[sched_getaffinity](https://linux.die.net/man/2/sched_getaffinity)** (2), **[sched_getcpu](https://linux.die.net/man/3/sched_getcpu)** (3), **[seekdir](https://linux.die.net/man/3/seekdir)** (3), **[select](https://linux.die.net/man/2/select)** (2), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[sem_wait](https://linux.die.net/man/3/sem_wait)** (3), **[semop](https://linux.die.net/man/2/semop)** (2), **[setbuf](https://linux.die.net/man/3/setbuf)** (3), **[setdomainname](https://linux.die.net/man/2/setdomainname)** (2), **[seteuid](https://linux.die.net/man/2/seteuid)** (2), **[setgroups](https://linux.die.net/man/2/setgroups)** (2), **[sethostid](https://linux.die.net/man/2/sethostid)** (2), **[setjmp](https://linux.die.net/man/3/setjmp)** (3), **[setns](https://linux.die.net/man/2/setns)** (2), **[setpgrp](https://linux.die.net/man/2/setpgrp)** (2), **[setresuid](https://linux.die.net/man/2/setresuid)** (2), **[setreuid](https://linux.die.net/man/2/setreuid)** (2), **[setstate](https://linux.die.net/man/3/setstate)** (3), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2), **[siginterrupt](https://linux.die.net/man/3/siginterrupt)** (3), **[signal](https://linux.die.net/man/2/signal)** (2), **[signbit](https://linux.die.net/man/3/signbit)** (3), **[signgam](https://linux.die.net/man/3/signgam)** (3), **[significand](https://linux.die.net/man/3/significand)** (3), **[sigpause](https://linux.die.net/man/3/sigpause)** (3), **[sigpending](https://linux.die.net/man/2/sigpending)** (2), **[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2), **[sigqueue](https://linux.die.net/man/2/sigqueue)** (2), **[sigqueue](https://linux.die.net/man/3/sigqueue)** (3), **[sigset](https://linux.die.net/man/3/sigset)** (3), **[sigsetops](https://linux.die.net/man/3/sigsetops)** (3), **[sigsuspend](https://linux.die.net/man/2/sigsuspend)** (2), **[sigtimedwait](https://linux.die.net/man/2/sigtimedwait)** (2), **[sigvec](https://linux.die.net/man/3/sigvec)** (3), **[sigwait](https://linux.die.net/man/3/sigwait)** (3), **[sin](https://linux.die.net/man/3/sin)** (3), **[sincos](https://linux.die.net/man/3/sincos)** (3), **[sinh](https://linux.die.net/man/3/sinh)** (3), **[sockatmark](https://linux.die.net/man/3/sockatmark)** (3), **[splice](https://linux.die.net/man/2/splice)** (2), **[sqrt](https://linux.die.net/man/3/sqrt)** (3), **[ssignal](https://linux.die.net/man/3/ssignal)** (3), **[stat](https://linux.die.net/man/2/stat)** (2), **[stime](https://linux.die.net/man/2/stime)** (2), **[stpncpy](https://linux.die.net/man/3/stpncpy)** (3), **[strchr](https://linux.die.net/man/3/strchr)** (3), **[strerror](https://linux.die.net/man/3/strerror)** (3), **[strfry](https://linux.die.net/man/3/strfry)** (3), **[strndup](https://linux.die.net/man/3/strndup)** (3), **[strnlen](https://linux.die.net/man/3/strnlen)** (3), **[strptime](https://linux.die.net/man/3/strptime)** (3), **[strsep](https://linux.die.net/man/3/strsep)** (3), **[strsignal](https://linux.die.net/man/3/strsignal)** (3), **[strstr](https://linux.die.net/man/3/strstr)** (3), **[strtod](https://linux.die.net/man/3/strtod)** (3), **[strtok_r](https://linux.die.net/man/3/strtok_r)** (3), **[strtol](https://linux.die.net/man/3/strtol)** (3), **[strtoull](https://linux.die.net/man/3/strtoull)** (3), **[strverscmp](https://linux.die.net/man/3/strverscmp)** (3), **[swab](https://linux.die.net/man/3/swab)** (3), **[symlink](https://linux.die.net/man/2/symlink)** (2), **[symlinkat](https://linux.die.net/man/2/symlinkat)** (2), **[sync](https://linux.die.net/man/2/sync)** (2), **[sync_file_range](https://linux.die.net/man/2/sync_file_range)** (2), **[syscall](https://linux.die.net/man/2/syscall)** (2), **[syslog](https://linux.die.net/man/3/syslog)** (3), **[sysv_signal](https://linux.die.net/man/3/sysv_signal)** (3), **[tan](https://linux.die.net/man/3/tan)** (3), **[tanh](https://linux.die.net/man/3/tanh)** (3), **[tcflush](https://linux.die.net/man/3/tcflush)** (3), **[tcgetsid](https://linux.die.net/man/3/tcgetsid)** (3), **[tee](https://linux.die.net/man/2/tee)** (2), **[telldir](https://linux.die.net/man/3/telldir)** (3), **[tempnam](https://linux.die.net/man/3/tempnam)** (3), **[tgamma](https://linux.die.net/man/3/tgamma)** (3), **[timegm](https://linux.die.net/man/3/timegm)** (3), **[timer_create](https://linux.die.net/man/2/timer_create)** (2), **[timer_delete](https://linux.die.net/man/2/timer_delete)** (2), **[timer_getoverrun](https://linux.die.net/man/2/timer_getoverrun)** (2), **[timer_settime](https://linux.die.net/man/2/timer_settime)** (2), **[timeradd](https://linux.die.net/man/3/timeradd)** (3), **[toascii](https://linux.die.net/man/3/toascii)** (3), **[trunc](https://linux.die.net/man/3/trunc)** (3), **[truncate](https://linux.die.net/man/2/truncate)** (2), **[tsearch](https://linux.die.net/man/3/tsearch)** (3), **[ttyslot](https://linux.die.net/man/3/ttyslot)** (3), **[tzset](https://linux.die.net/man/3/tzset)** (3), **[ualarm](https://linux.die.net/man/3/ualarm)** (3), **[unlinkat](https://linux.die.net/man/2/unlinkat)** (2), **[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3), **[unlockpt](https://linux.die.net/man/3/unlockpt)** (3), **[unsetenv](https://linux.die.net/man/3/unsetenv)** (3), **[unshare](https://linux.die.net/man/2/unshare)** (2), **[usleep](https://linux.die.net/man/3/usleep)** (3), **[utimensat](https://linux.die.net/man/2/utimensat)** (2), **[vfork](https://linux.die.net/man/2/vfork)** (2), **[vhangup](https://linux.die.net/man/2/vhangup)** (2), **[vmsplice](https://linux.die.net/man/2/vmsplice)** (2), **[wait](https://linux.die.net/man/2/wait)** (2), **[wait4](https://linux.die.net/man/2/wait4)** (2), **[wcpcpy](https://linux.die.net/man/3/wcpcpy)** (3), **[wcpncpy](https://linux.die.net/man/3/wcpncpy)** (3), **[wcscasecmp](https://linux.die.net/man/3/wcscasecmp)** (3), **[wcsdup](https://linux.die.net/man/3/wcsdup)** (3), **[wcsncasecmp](https://linux.die.net/man/3/wcsncasecmp)** (3), **[wcsnlen](https://linux.die.net/man/3/wcsnlen)** (3), **[wcsnrtombs](https://linux.die.net/man/3/wcsnrtombs)** (3), **[wcswidth](https://linux.die.net/man/3/wcswidth)** (3), **[wcwidth](https://linux.die.net/man/3/wcwidth)** (3), **[wordexp](https://linux.die.net/man/3/wordexp)** (3), **[writev](https://linux.die.net/man/2/writev)** (2), **[y0](https://linux.die.net/man/3/y0)** (3)