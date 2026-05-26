---
title: gnutls_pem_base64_decode_alloc(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pem_base64_decode_alloc"
---

# gnutls_pem_base64_decode_alloc(3) - Linux man page

## Name

gnutls_pem_base64_decode_alloc - decode base64 encoded data

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_pem_base64_decode_alloc(const char *** *header* **, const gnutls_datum_t *** *b64_data* **, gnutls_datum_t *** *result* **);**

## Arguments

const char * header
: The PEM header (eg. CERTIFICATE)

const gnutls_datum_t * b64_data
: contains the encoded data

gnutls_datum_t * result
: the place where decoded data lie

## Description

This function will decode the given encoded data. The decoded data will be allocated, and stored into result. If the header given is non null this function will search for "-----BEGIN header" and decode only this part. Otherwise it will decode the first PEM packet found.

You should use **gnutls_free()** to free the returned data.

## Returns

On success, **GNUTLS_E_SUCCESS** (0) is returned, otherwise an error code is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.