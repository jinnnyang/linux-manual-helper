---
title: gnutls_x509_crt_get_key_usage(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_key_usage"
---

# gnutls_x509_crt_get_key_usage(3) - Linux man page

## Name

gnutls_x509_crt_get_key_usage - return the certificate's key usage

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_key_usage(gnutls_x509_crt_t** *cert* **, unsigned int *** *key_usage* **, unsigned int *** *critical* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJmFhDRIWhxafGTZM1nLC6o&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQg07LfPB8v4iZ1Se_Eu_b8kAUyFab4vhkoOfm5BPZKBFoyOTn20DcKlS3m9SJbBbtXmmICvEaI0mLEB8mLJkD_aBdRPA)

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

unsigned int * key_usage
: where the key usage bits will be stored

unsigned int * critical
: will be non zero if the extension is marked as critical

## Description

This function will return certificate's key usage, by reading the keyUsage X.509 extension (2.5.29.15). The key usage value will

## Ored Values of the

**GNUTLS_KEY_DIGITAL_SIGNATURE** , **GNUTLS_KEY_NON_REPUDIATION** , **GNUTLS_KEY_KEY_ENCIPHERMENT** , **GNUTLS_KEY_DATA_ENCIPHERMENT** , **GNUTLS_KEY_KEY_AGREEMENT** , **GNUTLS_KEY_KEY_CERT_SIGN** , **GNUTLS_KEY_CRL_SIGN** , **GNUTLS_KEY_ENCIPHER_ONLY** , **GNUTLS_KEY_DECIPHER_ONLY** .

## Returns

the certificate key usage, or a negative value in case of parsing error. If the certificate does not contain the keyUsage extension **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** will be returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.