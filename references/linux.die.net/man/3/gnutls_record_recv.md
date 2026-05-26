---
title: gnutls_record_recv(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_record_recv"
---

# gnutls_record_recv(3) - Linux man page

## Name

gnutls_record_recv - reads data from the TLS record protocol

## Synopsis

**#include <gnutls/gnutls.h>**

**ssize_t gnutls_record_recv(gnutls_session_t** *session* **, void *** *data* **, size_t** *sizeofdata* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPM0Ye5bCueyWKEIwjyHMc0&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRldp6DGk1vjt3YBxqLR_uN-JI7MZ3CwVs_mnrlvZQqG3uixDwq6hFkej-vm7MIg6KEJIL4PnRlbvf37kHNaDtGTfqPbA)

gnutls_session_t session
: is a **gnutls_session_t** structure.

void * data
: the buffer that the data will be read into

size_t sizeofdata
: the number of requested bytes

## Description

This function has the similar semantics with **recv()** . The only difference is that it accepts a GnuTLS session, and uses different error codes.

In the special case that a server requests a renegotiation, the client may receive an error code of **GNUTLS_E_REHANDSHAKE** . This message may be simply ignored, replied with an alert **GNUTLS_A_NO_RENEGOTIATION** , or replied with a new handshake, depending on the client's will.

If **EINTR** is returned by the internal push function (the default is **recv()** ) then **GNUTLS_E_INTERRUPTED** will be returned. If **GNUTLS_E_INTERRUPTED** or **GNUTLS_E_AGAIN** is returned, you must call this function again to get the data. See also **gnutls_record_get_direction()** .

A server may also receive **GNUTLS_E_REHANDSHAKE** when a client has initiated a handshake. In that case the server can only initiate a handshake or terminate the connection.

## Returns

the number of bytes received and zero on EOF. A negative error code is returned in case of an error. The number of bytes received might be less than *sizeofdata* .

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.