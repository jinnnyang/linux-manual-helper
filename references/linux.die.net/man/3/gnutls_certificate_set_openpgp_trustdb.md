---
title: gnutls_certificate_set_openpgp_trustdb(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_openpgp_trustdb"
---

# gnutls_certificate_set_openpgp_trustdb(3) - Linux man page

## Name

gnutls_certificate_set_openpgp_trustdb - Used to set an GnuPG trustdb

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_certificate_set_openpgp_trustdb(gnutls_certificate_credentials_t** *res* **, const char *** *trustdb* **);**

## Arguments

gnutls_certificate_credentials_t res
: the destination context to save the data.

const char * trustdb
: is the trustdb filename

## Description

This funtion will set a GnuPG trustdb which will be used in key verification functions. Only version 3 trustdb files are supported.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>.

## Copyright

Copyright © 2004 Free Software Foundation.  
Permission is granted to make and distribute verbatim copies of this manual provided the copyright notice and this permission notice are preserved on all copies.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.