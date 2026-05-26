---
title: gnutls_extra_check_version(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_extra_check_version"
---

# gnutls_extra_check_version(3) - Linux man page

## Name

gnutls_extra_check_version - checks the libgnutls-extra version

## Synopsis

**#include <gnutls/extra.h>**

**const char * gnutls_extra_check_version(const char *** *req_version* **);**

## Arguments

const char * req_version
: version string to compare with, or **NULL** .

## Description

Check GnuTLS Extra Library version.

See **GNUTLS_EXTRA_VERSION** for a suitable *req_version* string.

## Return Value

Check that the version of the library is at minimum the one given as a string in *req_version* and return the actual version string of the library; return **NULL** if the condition is not met. If **NULL** is passed to this function no check is done and only the version string is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.