---
title: gnutls_handshake_get_last_in(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_handshake_get_last_in"
---

# gnutls_handshake_get_last_in(3) - Linux man page

## Name

gnutls_handshake_get_last_in - Returns the last handshake message received.

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_handshake_description_t gnutls_handshake_get_last_in(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

This function is only useful to check where the last performed handshake failed. If the previous handshake succeed or was not performed at all then no meaningful value will be returned.

Check **gnutls_handshake_description_t** in gnutls.h for the available handshake descriptions.

## Returns

the last handshake message type received, a **gnutls_handshake_description_t** .

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.