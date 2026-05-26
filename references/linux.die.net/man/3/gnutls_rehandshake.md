---
title: gnutls_rehandshake(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_rehandshake"
---

# gnutls_rehandshake(3) - Linux man page

## Name

gnutls_rehandshake - renegotiate security parameters

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_rehandshake(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

This function will renegotiate security parameters with the client. This should only be called in case of a server.

This message informs the peer that we want to renegotiate parameters (perform a handshake).

If this function succeeds (returns 0), you must call the **gnutls_handshake()** function in order to negotiate the new parameters.

If the client does not wish to renegotiate parameters he will should with an alert message, thus the return code will be **GNUTLS_E_WARNING_ALERT_RECEIVED** and the alert will be **GNUTLS_A_NO_RENEGOTIATION** . A client may also choose to ignore this message.

## Returns

**GNUTLS_E_SUCCESS** on success, otherwise an error.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.