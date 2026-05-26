---
title: "gdbm_file(3): Perl5 access to gdbm library - Linux man page"
source: "https://linux.die.net/man/3/gdbm_file"
---

# gdbm_file(3) - Linux man page

## Name

GDBM_File - Perl5 access to the gdbm library.

## Synopsis

```
use GDBM_File ;
tie %hash, 'GDBM_File', $filename, &GDBM_WRCREAT, 0640;
# Use the %hash array.
untie %hash ;
```

## Description

**GDBM_File** is a module which allows Perl programs to make use of the facilities provided by the GNU gdbm library. If you intend to use this module you should really have a copy of the gdbm manualpage at hand.

Most of the libgdbm.a functions are available through the GDBM_File interface.

## Availability

gdbm is available from any GNU archive. The master site is "ftp.gnu.org", but you are strongly urged to use one of the many mirrors. You can obtain a list of mirror sites from [http://www.gnu.org/order/ftp.html](http://www.gnu.org/order/ftp.html).

## Bugs

The available functions and the gdbm/perl interface need to be documented.

The GDBM error number and error message interface needs to be added.

## See Also

**[perl](https://linux.die.net/man/1/perl)** (1), **[db_file](https://linux.die.net/man/3/db_file)** (3), perldbmfilter.