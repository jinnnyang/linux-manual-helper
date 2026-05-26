---
title: gnutls_session_enable_compatibility_mode(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_session_enable_compatibility_mode"
---

# gnutls_session_enable_compatibility_mode(3) - Linux man page

## Name

gnutls_session_enable_compatibility_mode - disable certain features in TLS in order to honour compatibility

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_session_enable_compatibility_mode(gnutls_session_t** *session* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

## Description

This function can be used to disable certain (security) features in TLS in order to maintain maximum compatibility with buggy clients. It is equivalent to calling: **gnutls_record_disable_padding()**

Normally only servers that require maximum compatibility with everything out there, need to call this function.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.