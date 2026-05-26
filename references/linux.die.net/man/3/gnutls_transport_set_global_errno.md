---
title: gnutls_transport_set_global_errno(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_transport_set_global_errno"
---

# gnutls_transport_set_global_errno(3) - Linux man page

## Name

gnutls_transport_set_global_errno - API function

## Synopsis

**#include <gnutls/gnutls.h>**

**void gnutls_transport_set_global_errno(int** *err* **);**

## Arguments

int err
: error value to store in global errno variable.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEH1mHpIKKDo85XIs22rFLMY&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/3479c51c64e9415692967e14534f0f12-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7ohhpAwn0VFE0ijnTCv74qQ1UL0k96ILSq1Ok0OjIYeuUS7O3IRkIjE-l9IstBpvn0lR1wfjOL-X3ECHOWo6TPEFw5Q) Store *err* in the global errno variable. Useful values for *err* is EAGAIN and EINTR, other values are treated will be treated as real errors in the push/pull function.

This function is useful in replacement push/pull functions set by gnutls_transport_set_push_function and gnutls_transport_set_pullpush_function under Windows, where the replacement push/pull may not have access to the same *errno* variable that is used by GnuTLS (e.g., the application is linked to msvcr71.dll and gnutls is linked to msvcrt.dll).

Whether this function is thread safe or not depends on whether the global variable errno is thread safe, some system libraries make it a thread-local variable. When feasible, using the guaranteed thread-safe **gnutls_transport_set_errno()** may be better.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.