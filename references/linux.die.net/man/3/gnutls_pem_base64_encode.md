---
title: gnutls_pem_base64_encode(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_pem_base64_encode"
---

# gnutls_pem_base64_encode(3) - Linux man page

## Name

gnutls_pem_base64_encode - convert raw data to Base64 encoded

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_pem_base64_encode(const char *** *msg* **, const gnutls_datum_t *** *data* **, char *** *result* **, size_t *** *result_size* **);**

## Arguments

const char * msg
: is a message to be put in the header

const gnutls_datum_t * data
: contain the raw data

char * result
: the place where base64 data will be copied

size_t * result_size
: holds the size of the result

## Description

This function will convert the given data to printable data, using the base64 encoding. This is the encoding used in PEM messages.

The output string will be null terminated, although the size will not include the terminating null.

## Returns

On success **GNUTLS_E_SUCCESS** (0) is returned, **GNUTLS_E_SHORT_MEMORY_BUFFER** is returned if the buffer given is not long enough, or 0 on success.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.