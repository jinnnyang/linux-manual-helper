---
title: gnutls_safe_negotiation_set_initial(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_safe_negotiation_set_initial"
---

# gnutls_safe_negotiation_set_initial(3) - Linux man page

## Name

gnutls_safe_negotiation_set_initial - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_safe_negotiation_set_initial(gnutls_session_t** *session* **, int** *value* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

int value
: 0 to disable and 1 to enable

## Description

Used to enable and disable initial safe renegotiation for the current session. By default it is allowed for a client or server to not advertise safe renegotiation capability. Note however that the client can not tell whether it is currently under attack or not and so this default will be changed for clients as soon as the unsafe servers are not widely deployed anymore. There might be also cases where signalling a client of its insecurity by rejecting session by the servers might be beneficial.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.