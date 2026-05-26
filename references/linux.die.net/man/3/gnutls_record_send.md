---
title: gnutls_record_send(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_record_send"
---

# gnutls_record_send(3) - Linux man page

## Name

gnutls_record_send - sends to the peer the specified data

## Synopsis

**#include <gnutls/gnutls.h>**

**ssize_t gnutls_record_send(gnutls_session_t** *session* **, const void *** *data* **, size_t** *sizeofdata* **);**

## Arguments

gnutls_session_t session
: is a **gnutls_session_t** structure.

const void * data
: contains the data to send

size_t sizeofdata
: is the length of the data

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPM0Ye5bCueyWKEIwjyHMc0&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT2FXhYhyovYkXQ-DAR59a6Xo9HvOMdnOsHJz9tpRtq7h_YRNxqyuaaPs5spO-SteAjCfm7i9Fw02szuAFUqFnEGWAEzQ) This function has the similar semantics with **send()** . The only difference is that it accepts a GnuTLS session, and uses different error codes.

Note that if the send buffer is full, **send()** will block this function. See the **send()** documentation for full information. You can replace the default push function by using **gnutls_transport_set_ptr2()** with a call to **send()** with a MSG_DONTWAIT flag if blocking is a problem.

If the EINTR is returned by the internal push function (the default is **send()** } then **GNUTLS_E_INTERRUPTED** will be returned. If **GNUTLS_E_INTERRUPTED** or **GNUTLS_E_AGAIN** is returned, you must call this function again, with the same parameters; alternatively you could provide a **NULL** pointer for data, and 0 for size. cf. **gnutls_record_get_direction()** .

## Returns

the number of bytes sent, or a negative error code. The number of bytes sent might be less than *sizeofdata* . The maximum number of bytes this function can send in a single call depends on the negotiated maximum record size.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.