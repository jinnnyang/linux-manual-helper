---
title: gnutls_protocol_get_version(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_protocol_get_version"
---

# gnutls_protocol_get_version(3) - Linux man page

## Name

gnutls_protocol_get_version - Returns the version of the currently used protocol

## Synopsis

**#include <gnutls/gnutls.h>**

**gnutls_protocol_t gnutls_protocol_get_version(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

Get TLS version, a **gnutls_protocol_t** value.

## Returns

the version of the currently used protocol.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.