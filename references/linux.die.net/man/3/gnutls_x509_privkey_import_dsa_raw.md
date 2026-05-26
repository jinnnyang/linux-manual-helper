---
title: gnutls_x509_privkey_import_dsa_raw(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_x509_privkey_import_dsa_raw"
---

# gnutls_x509_privkey_import_dsa_raw(3) - Linux man page

## Name

gnutls_x509_privkey_import_dsa_raw - import a raw DSA key

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_privkey_import_dsa_raw(gnutls_x509_privkey_t** *key* **, const gnutls_datum_t *** *p* **, const gnutls_datum_t *** *q* **, const gnutls_datum_t *** *g* **, const gnutls_datum_t *** *y* **, const gnutls_datum_t *** *x* **);**

## Arguments

gnutls_x509_privkey_t key
: The structure to store the parsed key

const gnutls_datum_t * p
: holds the p

const gnutls_datum_t * q
: holds the q

const gnutls_datum_t * g
: holds the g

const gnutls_datum_t * y
: holds the y

const gnutls_datum_t * x
: holds the x

## Description

This function will convert the given DSA raw parameters to the native **gnutls_x509_privkey_t** format. The output will be stored in *key* .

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