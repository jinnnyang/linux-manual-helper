---
title: gnutls_certificate_set_dh_params(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_dh_params"
---

# gnutls_certificate_set_dh_params(3) - Linux man page

## Name

gnutls_certificate_set_dh_params - set the DH parameters for a server to use

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_certificate_set_dh_params(gnutls_certificate_credentials_t** *res* **, gnutls_dh_params_t** *dh_params* **);**

## Arguments

gnutls_certificate_credentials_t res
: is a gnutls_certificate_credentials_t structure

gnutls_dh_params_t dh_params
: is a structure that holds Diffie-Hellman parameters.

## Description

This function will set the Diffie-Hellman parameters for a certificate server to use. These parameters will be used in Ephemeral Diffie-Hellman cipher suites. Note that only a pointer to the parameters are stored in the certificate handle, so if you deallocate the parameters before the certificate is deallocated, you must change the parameters stored in the certificate first.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.