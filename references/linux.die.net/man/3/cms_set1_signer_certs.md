---
title: cms_set1_signer_certs(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cms_set1_signer_certs"
---

# cms_set1_signer_certs(3) - Linux man page

## Name

```
CMS_get0_SignerInfos, CMS_SignerInfo_get0_signer_id, CMS_SignerInfo_cert_cmp, CMS_set1_signer_certs - CMS signedData signer functions.
```

## Synopsis

```
#include <openssl/cms.h>

STACK_OF(CMS_SignerInfo) *CMS_get0_SignerInfos(CMS_ContentInfo *cms);

int CMS_SignerInfo_get0_signer_id(CMS_SignerInfo *si, ASN1_OCTET_STRING **keyid, X509_NAME **issuer, ASN1_INTEGER **sno);
int CMS_SignerInfo_cert_cmp(CMS_SignerInfo *si, X509 *cert);
void CMS_SignerInfo_set1_signer_cert(CMS_SignerInfo *si, X509 *signer);
```

## Description

The function *CMS_get0_SignerInfos()* returns all the CMS_SignerInfo structures associated with a CMS signedData structure.

*CMS_SignerInfo_get0_signer_id()* retrieves the certificate signer identifier associated with a specific CMS_SignerInfo structure **si** . Either the keyidentifier will be set in **keyid** or **both** issuer name and serial number in **issuer** and **sno** .

*CMS_SignerInfo_cert_cmp()* compares the certificate **cert** against the signer identifier **si** . It returns zero if the comparison is successful and non zero if not.

*CMS_SignerInfo_set1_signer_cert()* sets the signers certificate of **si** to **signer** .

## Notes

The main purpose of these functions is to enable an application to lookup signers certificates using any appropriate technique when the simpler method of *CMS_verify()* is not appropriate.

In typical usage and application will retrieve all CMS_SignerInfo structures using *CMS_get0_SignerInfo()* and retrieve the identifier information using CMS . It will then obtain the signer certificate by some unspecified means (or return and error if it cannot be found) and set it using *CMS_SignerInfo_set1_signer_cert()* .

Once all signer certificates have been set *CMS_verify()* can be used.

Although *CMS_get0_SignerInfos()* can return NULL is an error occur **or** if there are no signers this is not a problem in practice because the only error which can occur is if the **cms** structure is not of type signedData due to application error.

## Return Values

*CMS_get0_SignerInfos()* returns all CMS_SignerInfo structures, or NULL there are no signers or an error occurs.

*CMS_SignerInfo_get0_signer_id()* returns 1 for success and 0 for failure.

*CMS_SignerInfo_cert_cmp()* returns 0 for a successful comparison and non zero otherwise.

*CMS_SignerInfo_set1_signer_cert()* does not return a value.

Any error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_verify](https://linux.die.net/man/3/cms_verify)** (3)

## History

These functions were first was added to OpenSSL 0.9.8

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDTWsk7lzFks9-TG-T_d4JE&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQVuuuULEWttTHYrwlPpTNSM1EEbniFG3b3kIpcGYVdQc0FlWnL403xx4sLBuAG1t1JSRASiLNHZ9LvHFjfVPbFd6F2Ng)