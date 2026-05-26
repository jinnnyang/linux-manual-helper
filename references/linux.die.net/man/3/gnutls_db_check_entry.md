---
title: gnutls_db_check_entry(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_db_check_entry"
---

# gnutls_db_check_entry(3) - Linux man page

## Name

gnutls_db_check_entry - check if the given db entry has expired

## Synopsis

**#include <gnutls/gnutls.h>**

**int gnutls_db_check_entry(gnutls_session_t** *session* **, gnutls_datum_t** *session_entry* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

gnutls_datum_t session_entry
: is the session data (not key)

## Description

Check if database entry has expired. This function is to be used when you want to clear unnesessary session which occupy space in your backend.

## Returns

Returns **GNUTLS_E_EXPIRED** , if the database entry has expired or 0 otherwise.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.