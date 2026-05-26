---
title: gnutls_x509_crl_set_authority_key_id(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_crl_set_authority_key_id"
---

# gnutls_x509_crl_set_authority_key_id(3) - Linux man page

## Name

gnutls_x509_crl_set_authority_key_id - Set the CRL's authority key id

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crl_set_authority_key_id(gnutls_x509_crl_t** *crl* **, const void *** *id* **, size_t** *id_size* **);**

## Arguments

gnutls_x509_crl_t crl
: a CRL of type **gnutls_x509_crl_t**

const void * id
: The key ID

size_t id_size
: Holds the size of the serial field.

## Description

This function will set the CRL's authority key ID extension. Only the keyIdentifier field can be set with this function.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Since

2.8.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.