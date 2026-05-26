---
title: mkc_check_header(1) - Linux man page
source: "https://linux.die.net/man/1/mkc_check_header"
---

# mkc_check_header(1) - Linux man page

## Name

mkc_check_header - detects presense of header file.

## Synopsis

**mkc_check_header** *<header>* **  
mkc_check_header** *-h|--help*

## Description

**mkc_check_header** detects presense of header file by compiling a test program. As a result it prints either 1 (true) or 0 (false) to stdout.

## Options

**-h|--help**

: display help message

## Environment

**CC**

Compiler. By default *cc* is used.
**CPPFLAGS, CFLAGS**
: Options passed to the compiler, for example -I for additional directories that contain header files.

**MKC_VERBOSE**
: If set to 1, verbose messages are output to stderr.

**MKC_SHOW_CACHED**
: If set to 1 and MKC_VERBOSE is set to 1, cached results are output to stderr.

**MKC_CACHEDIR**
: Directory where temporary and cache files are created. If unset they are created in a current directory.

**MKC_NOCACHE**
: All results are cached unless MKC_NOCACHE variable is set to 1.

**MKC_DELETE_TMPFILES**
: If set to 1, temporary files are removed.

## Examples

```
mkc_check_header stdint.h
mkc_check_header getopt.h
```

## Author

Aleksey Cheusov <[vle@gmx.net](mailto:vle@gmx.net)>

## Referenced By

**[mk-configure](https://linux.die.net/man/7/mk-configure)** (7)