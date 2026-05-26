---
title: "fopen(3): stream open functions - Linux man pagetemu"
source: "https://linux.die.net/man/3/fopen"
---

# fopen(3) - Linux man page

## Name

fopen, fdopen, freopen - stream open functions

## Synopsis

```
#include <stdio.h>

FILE *fopen(const char *  path  , const char *  mode  );

FILE *fdopen(int   fd  , const char *  mode  );

FILE *freopen(const char *  path  , const char *  mode  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**fdopen** (): _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _POSIX_SOURCE

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEltsNxqDwkK7eeyCbziBoo&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQd4bMB6qJEqtMK-1IsT8FvPbszNjxUJ4oZo4Qvyj13yDPP6M4dO27d18CUZdjop0R-q1Bzmh0w3w15aiXbUYEKomzX3Q)

The **fopen** () function opens the file whose name is the string pointed to by *path* and associates a stream with it.

The argument *mode* points to a string beginning with one of the following sequences (possibly followed by additional characters, as described below):

**r**

Open text file for reading. The stream is positioned at the beginning of the file.

**r+**

Open for reading and writing. The stream is positioned at the beginning of the file.

**w**

Truncate file to zero length or create text file for writing. The stream is positioned at the beginning of the file.

**w+**

Open for reading and writing. The file is created if it does not exist, otherwise it is truncated. The stream is positioned at the beginning of the file.

**a**

Open for appending (writing at end of file). The file is created if it does not exist. The stream is positioned at the end of the file.

**a+**

Open for reading and appending (writing at end of file). The file is created if it does not exist. The initial file position for reading is at the beginning of the file, but output is always appended to the end of the file.
The *mode* string can also include the letter 'b' either as a last character or as a character between the characters in any of the two-character strings described above. This is strictly for compatibility with C89 and has no effect; the 'b' is ignored on all POSIX conforming systems, including Linux. (Other systems may treat text files and binary files differently, and adding the 'b' may be a good idea if you do I/O to a binary file and expect that your program may be ported to non-UNIX environments.)

See NOTES below for details of glibc extensions for *mode* .

Any created files will have mode **S_IRUSR** | **S_IWUSR** | **S_IRGRP** | **S_IWGRP** | **S_IROTH** | **S_IWOTH** (0666), as modified by the process's umask value (see **[umask](https://linux.die.net/man/2/umask)** (2)).

Reads and writes may be intermixed on read/write streams in any order. Note that ANSI C requires that a file positioning function intervene between output and input, unless an input operation encounters end-of-file. (If this condition is not met, then a read is allowed to return the result of writes other than the most recent.) Therefore it is good practice (and indeed sometimes necessary under Linux) to put an **[fseek](https://linux.die.net/man/3/fseek)** (3) or **[fgetpos](https://linux.die.net/man/3/fgetpos)** (3) operation between write and read operations on such a stream. This operation may be an apparent no-op (as in *fseek(..., 0L, SEEK_CUR)* called for its synchronizing side effect.

Opening a file in append mode ( **a** as the first character of *mode* ) causes all subsequent write operations to this stream to occur at end-of-file, as if preceded the call:

```
fseek(stream, 0, SEEK_END);
```

The **fdopen** () function associates a stream with the existing file descriptor, *fd* . The *mode* of the stream (one of the values "r", "r+", "w", "w+", "a", "a+") must be compatible with the mode of the file descriptor. The file position indicator of the new stream is set to that belonging to *fd* , and the error and end-of-file indicators are cleared. Modes "w" or "w+" do not cause truncation of the file. The file descriptor is not dup'ed, and will be closed when the stream created by **fdopen** () is closed. The result of applying **fdopen** () to a shared memory object is undefined.

The **freopen** () function opens the file whose name is the string pointed to by *path* and associates the stream pointed to by *stream* with it. The original stream (if it exists) is closed. The *mode* argument is used just as in the **fopen** () function. The primary use of the **freopen** () function is to change the file associated with a standard text stream ( *stderr* , *stdin* , or *stdout* ).

## Return Value

Upon successful completion **fopen** (), **fdopen** () and **freopen** () return a *FILE* pointer. Otherwise, NULL is returned and *errno* is set to indicate the error.

## Errors

**EINVAL**

The *mode* provided to **fopen** (), **fdopen** (), or **freopen** () was invalid.
The **fopen** (), **fdopen** () and **freopen** () functions may also fail and set *errno* for any of the errors specified for the routine **[malloc](https://linux.die.net/man/3/malloc)** (3).

The **fopen** () function may also fail and set *errno* for any of the errors specified for the routine **[open](https://linux.die.net/man/2/open)** (2).

The **fdopen** () function may also fail and set *errno* for any of the errors specified for the routine **[fcntl](https://linux.die.net/man/2/fcntl)** (2).

The **freopen** () function may also fail and set *errno* for any of the errors specified for the routines **[open](https://linux.die.net/man/2/open)** (2), **[fclose](https://linux.die.net/man/3/fclose)** (3) and **[fflush](https://linux.die.net/man/3/fflush)** (3).

## Conforming To

The **fopen** () and **freopen** () functions conform to C89. The **fdopen** () function conforms to POSIX.1-1990.

## Notes

**Glibc notes**

The GNU C library allows the following extensions for the string specified in *mode* :
**c** (since glibc 2.3.3)
: Do not make the open operation, or subsequent read and write operations, thread cancellation points. This flag is ignored for **fdopen** ().

**e** (since glibc 2.7)
: Open the file with the **O_CLOEXEC** flag. See **[open](https://linux.die.net/man/2/open)** (2) for more information. This flag is ignored for **fdopen** ().

**m** (since glibc 2.3)
: Attempt to access the file using **[mmap](https://linux.die.net/man/2/mmap)** (2), rather than I/O system calls ( **[read](https://linux.die.net/man/2/read)** (2), **[write](https://linux.die.net/man/2/write)** (2)). Currently, use of **[mmap](https://linux.die.net/man/2/mmap)** (2) is only attempted for a file opened for reading.

**x**

Open the file exclusively (like the **O_EXCL** flag of **[open](https://linux.die.net/man/2/open)** (2)). If the file already exists, **fopen** () fails, and sets *errno* to **EEXIST** . This flag is ignored for **fdopen** ().
In addition to the above characters, **fopen** () and **freopen** () support the following syntax in *mode* :

**,ccs=** *string*

The given *string* is taken as the name of a coded character set and the stream is marked as wide-oriented. Thereafter, internal conversion functions convert I/O to and from the character set *string* . If the **,ccs=** *string* syntax is not specified, then the wide-orientation of the stream is determined by the first file operation. If that operation is a wide-character operation, the stream is marked wide-oriented, and functions to convert to the coded character set are loaded.

## Bugs

When parsing for individual flag characters in *mode* (i.e., the characters preceding the "ccs" specification), the glibc implementation of **fopen** () and **freopen** () limits the number of characters examined in *mode* to 7 (or, in glibc versions before 2.14, to 6, which was not enough to include possible specifications such as "rb+cmxe"). The current implementation of **fdopen** () parses at most 5 characters in *mode* .

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[fclose](https://linux.die.net/man/3/fclose)** (3), **[fileno](https://linux.die.net/man/3/fileno)** (3), **[fmemopen](https://linux.die.net/man/3/fmemopen)** (3), **[fopencookie](https://linux.die.net/man/3/fopencookie)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fopen](https://linux.die.net/man/3/explain_fopen)** (3), **[explain_fopen_or_die](https://linux.die.net/man/3/explain_fopen_or_die)** (3), **[fcloseall](https://linux.die.net/man/3/fcloseall)** (3), **[fgetgrent](https://linux.die.net/man/3/fgetgrent)** (3), **[fgetln](https://linux.die.net/man/3/fgetln)** (3), **[fgetpwent](https://linux.die.net/man/3/fgetpwent)** (3), **[fgets](https://linux.die.net/man/3/fgets)** (3), **[fgetwc](https://linux.die.net/man/3/fgetwc)** (3), **[fgetws](https://linux.die.net/man/3/fgetws)** (3), **[fputwc](https://linux.die.net/man/3/fputwc)** (3), **[fputws](https://linux.die.net/man/3/fputws)** (3), **[getline](https://linux.die.net/man/3/getline)** (3), **[getmntent](https://linux.die.net/man/3/getmntent)** (3), **[gvpr](https://linux.die.net/man/1/gvpr)** (1), **[mbkfopen](https://linux.die.net/man/3/mbkfopen)** (3), **[openfilechnl](https://linux.die.net/man/3/openfilechnl)** (3), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[perlopentut](https://linux.die.net/man/1/perlopentut)** (1), **[popen](https://linux.die.net/man/3/popen)** (3), **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3), **[putc](https://linux.die.net/man/3/putc)** (3), **[rfio_fopen](https://linux.die.net/man/3/rfio_fopen)** (3), **[setbuf](https://linux.die.net/man/3/setbuf)** (3), **[snmpd.conf](https://linux.die.net/man/5/snmpd.conf)** (5), **[stdin](https://linux.die.net/man/3/stdin)** (3), **[tcl_openfilechannel](https://linux.die.net/man/3/tcl_openfilechannel)** (3), **[tstdio](https://linux.die.net/man/3/tstdio)** (3), **[xs](https://linux.die.net/man/1/xs)** (1), **[zzip_freopen](https://linux.die.net/man/3/zzip_freopen)** (3)