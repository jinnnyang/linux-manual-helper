---
title: gnutls_certificate_set_openpgp_key_file2(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_certificate_set_openpgp_key_file2"
---

# gnutls_certificate_set_openpgp_key_file2(3) - Linux man page

## Name

gnutls_certificate_set_openpgp_key_file2 - Used to set OpenPGP keys

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_certificate_set_openpgp_key_file2(gnutls_certificate_credentials_t** *res* **, const char *** *certfile* **, const char *** *keyfile* **, const char *** *subkey_id* **, gnutls_openpgp_crt_fmt_t** *format* **);**

## Arguments

gnutls_certificate_credentials_t res
: the destination context to save the data.

const char * certfile
: the file that contains the public key.

const char * keyfile
: the file that contains the secret key.

const char * subkey_id
: a hex encoded subkey id

gnutls_openpgp_crt_fmt_t format
: the format of the keys

## Description

This funtion is used to load OpenPGP keys into the GnuTLS credential structure. The files should contain non encrypted keys.

The special keyword "auto" is also accepted as *subkey_id* . In that case the **gnutls_openpgp_crt_get_auth_subkey()** will be used to retrieve the subkey.

## Returns

On success, **GNUTLS_E_SUCCESS** is returned, otherwise a negative error value.

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.