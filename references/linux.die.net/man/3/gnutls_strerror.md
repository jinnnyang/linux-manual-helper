---
title: gnutls_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_strerror"
---

# gnutls_strerror(3) - Linux man page

## Name

gnutls_strerror - Returns a string with a description of an error

## Synopsis

**#include <gnutls/gnutls.h>**

**const char * gnutls_strerror(int** *error* **);**

## Arguments

int error
: is a GnuTLS error code, a negative value

## Description

This function is similar to **strerror()** . Differences: it accepts an error number returned by a gnutls function; In case of an unknown error a descriptive string is sent instead of NULL.

Error codes are always a negative value.

## Returns

A string explaining the GnuTLS error message.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.