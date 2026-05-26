---
title: "gnutls_ia_verify_endphase(3): API function - Linux man page"
source: "https://linux.die.net/man/3/gnutls_ia_verify_endphase"
---

# gnutls_ia_verify_endphase(3) - Linux man page

## Name

gnutls_ia_verify_endphase - API function

## Synopsis

**#include <gnutls/extra.h>**

**int gnutls_ia_verify_endphase(gnutls_session_t** *session* **, const char *** *checksum* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

const char * checksum
: 12-byte checksum data, received from **gnutls_ia_recv()** .

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=& Verify TLS/IA end phase checksum data. If verification fails, the **GNUTLS_A_INNER_APPLICATION_VERIFICATION** alert is sent to the other sie.

This function is called when **gnutls_ia_recv()** return **GNUTLS_E_WARNING_IA_IPHF_RECEIVED** or **GNUTLS_E_WARNING_IA_FPHF_RECEIVED** .

## Return Value

Return 0 on successful verification, or an error code. If the checksum verification of the end phase message fails, **GNUTLS_E_IA_VERIFY_FAILED** is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.