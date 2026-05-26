---
title: gnutls_sign_algorithm_get_requested(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_sign_algorithm_get_requested"
---

# gnutls_sign_algorithm_get_requested(3) - Linux man page

## Name

gnutls_sign_algorithm_get_requested - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_sign_algorithm_get_requested(gnutls_session_t** *session* **, size_t** *indx* **, gnutls_sign_algorithm_t *** *algo* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

size_t indx
: is an index of the signature algorithm to return

gnutls_sign_algorithm_t * algo
: the returned certificate type will be stored there

## Description

Returns the signature algorithm specified by index that was requested by the peer. If the specified index has no data available this function returns **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** . If the negotiated TLS version does not support signature algorithms then **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** will be returned even for the first index. The first index is 0.

This function is useful in the certificate callback functions to assist in selecting the correct certificate.

## Returns

On success, **GNUTLS_E_SUCCESS** (0) is returned, otherwise an error code is returned.

## Since

2.10.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.