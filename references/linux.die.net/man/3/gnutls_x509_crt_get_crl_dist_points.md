---
title: gnutls_x509_crt_get_crl_dist_points(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/gnutls_x509_crt_get_crl_dist_points"
---

# gnutls_x509_crt_get_crl_dist_points(3) - Linux man page

## Name

gnutls_x509_crt_get_crl_dist_points - This function returns the CRL distribution points

## Synopsis

**#include <gnutls/x509.h>**

**int gnutls_x509_crt_get_crl_dist_points(gnutls_x509_crt_t** *cert* **, unsigned int** *seq* **, void *** *ret* **, size_t *** *ret_size* **, unsigned int *** *reason_flags* **, unsigned int *** *critical* **);**

## Arguments

gnutls_x509_crt_t cert
: should contain a **gnutls_x509_crt_t** structure

unsigned int seq
: specifies the sequence number of the distribution point (0 for the first one, 1 for the second etc.)

void * ret
: is the place where the distribution point will be copied to

size_t * ret_size
: holds the size of ret.

unsigned int * reason_flags
: Revocation reasons flags.

unsigned int * critical
: will be non zero if the extension is marked as critical (may be null)

## Description

This function will return the CRL distribution points (2.5.29.31), contained in the given certificate.

*reason_flags* should be an ORed sequence of GNUTLS_CRL_REASON_UNUSED, GNUTLS_CRL_REASON_KEY_COMPROMISE, GNUTLS_CRL_REASON_CA_COMPROMISE, GNUTLS_CRL_REASON_AFFILIATION_CHANGED, GNUTLS_CRL_REASON_SUPERSEEDED, GNUTLS_CRL_REASON_CESSATION_OF_OPERATION, GNUTLS_CRL_REASON_CERTIFICATE_HOLD, GNUTLS_CRL_REASON_PRIVILEGE_WITHDRAWN, GNUTLS_CRL_REASON_AA_COMPROMISE, or zero for all possible reasons.

This is specified in X509v3 Certificate Extensions. GNUTLS will return the distribution point type, or a negative error code on error.

## Returns

**GNUTLS_E_SHORT_MEMORY_BUFFER** and updates & *ret_size* if & *ret_size* is not enough to hold the distribution point, or the type of the distribution point if everything was ok. The type is one of the enumerated **gnutls_x509_subject_alt_name_t** . If the certificate does not have an Alternative name with the specified sequence number then **GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE** is returned.

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEN8-A9UUzkVJJLOC_rH1hoM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRrQ-RJt7JcLMQfqb3fHVJXBvrdGBu0T0EGA5sDADh2uCFM-DaO2i58Tj0QNMQ4L3tl9DeihtTdByCtKMvd-hBK4Hg4Ew)