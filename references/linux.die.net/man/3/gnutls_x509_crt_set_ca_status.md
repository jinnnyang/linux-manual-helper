---
title: gnutls_x509_crt_set_ca_status(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crt_set_ca_status"
---

# gnutls_x509_crt_set_ca_status(3) - Linux man page

## Name

gnutls_x509_crt_set_ca_status - Set the basicConstraints extension

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_set_ca_status(gnutls_x509_crt_t** *crt* **, unsigned int** *ca* **);**

## Arguments

gnutls_x509_crt_t crt
: a certificate of type **gnutls_x509_crt_t**

unsigned int ca
: ***[true](https://linux.die.net/man/1/true)** (1)* or **false** (0). Depending on the Certificate authority status.

## Description

This function will set the basicConstraints certificate extension. Use **gnutls_x509_crt_set_basic_constraints()** if you want to control the pathLenConstraint field too.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.