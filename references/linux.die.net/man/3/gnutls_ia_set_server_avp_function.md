---
title: gnutls_ia_set_server_avp_function(3) - Linux man page
source: "https://linux.die.net/man/3/gnutls_ia_set_server_avp_function"
---

# gnutls_ia_set_server_avp_function(3) - Linux man page

## Name

gnutls_ia_set_server_avp_function - Used to set a AVP callback

## Synopsis

**#include <gnutls/extra.h>**

**void gnutls_ia_set_server_avp_function(gnutls_ia_server_credentials_t** *cred* **, gnutls_ia_avp_func** *avp_func* **);**

## Arguments

gnutls_ia_server_credentials_t cred
: is a **gnutls_ia_server_credentials_t** structure.

gnutls_ia_avp_func avp_func

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=& Set the TLS/IA AVP callback handler used for the session.

The callback's function form is: int (*avp_func) (gnutls_session_t session, void *ptr, const char *last, size_t lastlen, char **next, size_t *nextlen);

The *session* parameter is the **gnutls_session_t** structure corresponding to the current session. The *ptr* parameter is the application hook pointer, set through **gnutls_ia_set_server_avp_ptr()** . The AVP received from the client is present in *last* of *lastlen* size. The newly allocated output AVP to send to the client should be placed in * *next* of * *nextlen* size.

The AVP callback is called to process incoming AVPs from the client, and to get a new AVP to send to the client. It can also be used to instruct the TLS/IA handshake to do go into the Intermediate or Final phases. It return a negative error code, or a **gnutls_ia_apptype_t** message type.

The callback may invoke **gnutls_ia_permute_inner_secret()** to mix any generated session keys with the TLS/IA inner secret.

Specifically, return **GNUTLS_IA_APPLICATION_PAYLOAD** (0) to send another AVP to the client, return ***GNUTLS_IA_INTERMEDIATE_PHASE_FINISHED** (1)* to indicate that an IntermediatePhaseFinished message should be sent, and return ***GNUTLS_IA_FINAL_PHASE_FINISHED** (2)* to indicate that an FinalPhaseFinished message should be sent. In the last two cases, the contents of the *next* and *nextlen* parameter is not used.

Note that the callback must use allocate the *next* parameter using **gnutls_malloc()** , because it is released via **gnutls_free()** by the TLS/IA handshake function.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.