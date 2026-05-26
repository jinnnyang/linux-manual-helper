---
title: gnutls_pem_base64_encode_alloc(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pem_base64_encode_alloc"
---

# gnutls_pem_base64_encode_alloc(3) - Linux man page

## Name

gnutls_pem_base64_encode_alloc - convert raw data to Base64 encoded

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_pem_base64_encode_alloc(const char *** *msg* **, const gnutls_datum_t *** *data* **, gnutls_datum_t *** *result* **);**

## Arguments

const char * msg
: is a message to be put in the encoded header

const gnutls_datum_t * data
: contains the raw data

gnutls_datum_t * result
: will hold the newly allocated encoded data

## Description

This function will convert the given data to printable data, using the base64 encoding. This is the encoding used in PEM messages. This function will allocate the required memory to hold the encoded data.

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