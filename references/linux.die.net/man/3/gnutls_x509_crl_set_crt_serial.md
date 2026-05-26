---
title: gnutls_x509_crl_set_crt_serial(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crl_set_crt_serial"
---

# gnutls_x509_crl_set_crt_serial(3) - Linux man page

## Name

gnutls_x509_crl_set_crt_serial - This function will set a revoked certificate's serial number

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crl_set_crt_serial(gnutls_x509_crl_t** *crl* **, const void *** *serial* **, size_t** *serial_size* **, time_t** *revocation_time* **);**

## Arguments

gnutls_x509_crl_t crl
: should contain a gnutls_x509_crl_t structure

const void * serial
: The revoked certificate's serial number

size_t serial_size
: Holds the size of the serial field.

time_t revocation_time
: The time this certificate was revoked

## Description

This function will set a revoked certificate's serial number to the CRL.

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