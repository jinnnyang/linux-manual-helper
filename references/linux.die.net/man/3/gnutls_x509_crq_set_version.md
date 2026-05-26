---
title: gnutls_x509_crq_set_version(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crq_set_version"
---

# gnutls_x509_crq_set_version(3) - Linux man page

## Name

gnutls_x509_crq_set_version - This function will set the Certificate request version

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crq_set_version(gnutls_x509_crq_t** *crq* **, unsigned int** *version* **);**

## Arguments

gnutls_x509_crq_t crq
: should contain a gnutls_x509_crq_t structure

unsigned int version
: holds the version number. For v1 Requests must be 1.

## Description

This function will set the version of the certificate request. For version 1 requests this must be one.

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