---
title: gnutls_cipher_get_key_size(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_cipher_get_key_size"
---

# gnutls_cipher_get_key_size(3) - Linux man page

## Name

gnutls_cipher_get_key_size - Returns the length of the cipher's key size

## Synopsis

**#include <gnutls/gnutls.h>**

**size_t gnutls_cipher_get_key_size(gnutls_cipher_algorithm_t** *algorithm* **);**

## Arguments

gnutls_cipher_algorithm_t algorithm
: is an encryption algorithm

## Description

Get key size for cipher.

## Returns

length (in bytes) of the given cipher's key size, or 0 if the given cipher is invalid.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.