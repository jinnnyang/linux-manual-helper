---
title: cms_get0_recipientinfos(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/cms_get0_recipientinfos"
---

# cms_get0_recipientinfos(3) - Linux man page

## Name

```
CMS_get0_RecipientInfos, CMS_RecipientInfo_type, CMS_RecipientInfo_ktri_get0_signer_id,CMS_RecipientInfo_ktri_cert_cmp, CMS_RecipientInfo_set0_pkey, CMS_RecipientInfo_kekri_get0_id, CMS_RecipientInfo_kekri_id_cmp, CMS_RecipientInfo_set0_key, CMS_RecipientInfo_decrypt - CMS envelopedData RecipientInfo routines
```

## Synopsis

```
#include <openssl/cms.h>

STACK_OF(CMS_RecipientInfo) *CMS_get0_RecipientInfos(CMS_ContentInfo *cms);
int CMS_RecipientInfo_type(CMS_RecipientInfo *ri);

int CMS_RecipientInfo_ktri_get0_signer_id(CMS_RecipientInfo *ri, ASN1_OCTET_STRING **keyid, X509_NAME **issuer, ASN1_INTEGER **sno);
int CMS_RecipientInfo_ktri_cert_cmp(CMS_RecipientInfo *ri, X509 *cert);
int CMS_RecipientInfo_set0_pkey(CMS_RecipientInfo *ri, EVP_PKEY *pkey);

int CMS_RecipientInfo_kekri_get0_id(CMS_RecipientInfo *ri, X509_ALGOR **palg, ASN1_OCTET_STRING **pid, ASN1_GENERALIZEDTIME **pdate, ASN1_OBJECT **potherid, ASN1_TYPE **pothertype);
int CMS_RecipientInfo_kekri_id_cmp(CMS_RecipientInfo *ri, const unsigned char *id, size_t idlen);
int CMS_RecipientInfo_set0_key(CMS_RecipientInfo *ri, unsigned char *key, size_t keylen);

int CMS_RecipientInfo_decrypt(CMS_ContentInfo *cms, CMS_RecipientInfo *ri);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKIDUdaiL-luzP3tPkoI5tw&pixel=true) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The function *CMS_get0_RecipientInfos()* returns all the CMS_RecipientInfo structures associated with a CMS EnvelopedData structure.

*CMS_RecipientInfo_type()* returns the type of CMS_RecipientInfo structure **ri** . It will currently return CMS_RECIPINFO_TRANS , CMS_RECIPINFO_AGREE , CMS_RECIPINFO_KEK , CMS_RECIPINFO_PASS , or CMS_RECIPINFO_OTHER .

*CMS_RecipientInfo_ktri_get0_signer_id()* retrieves the certificate recipient identifier associated with a specific CMS_RecipientInfo structure **ri** , which must be of type CMS_RECIPINFO_TRANS . Either the keyidentifier will be set in **keyid** or **both** issuer name and serial number in **issuer** and **sno** .

*CMS_RecipientInfo_ktri_cert_cmp()* compares the certificate **cert** against the CMS_RecipientInfo structure **ri** , which must be of type CMS_RECIPINFO_TRANS . It returns zero if the comparison is successful and non zero if not.

*CMS_RecipientInfo_set0_pkey()* associates the private key **pkey** with the CMS_RecipientInfo structure **ri** , which must be of type CMS_RECIPINFO_TRANS .

*CMS_RecipientInfo_kekri_get0_id()* retrieves the key information from the CMS_RecipientInfo structure **ri** which must be of type CMS_RECIPINFO_KEK . Any of the remaining parameters can be NULL if the application is not interested in the value of a field. Where a field is optional and absent NULL will be written to the corresponding parameter. The keyEncryptionAlgorithm field is written to **palg** , the **keyIdentifier** field is written to **pid** , the **date** field if present is written to **pdate** , if the **other** field is present the components **keyAttrId** and **keyAttr** are written to parameters **potherid** and **pothertype** .

*CMS_RecipientInfo_kekri_id_cmp()* compares the ID in the **id** and **idlen** parameters against the **keyIdentifier** CMS_RecipientInfo structure **ri** , which must be of type CMS_RECIPINFO_KEK . It returns zero if the comparison is successful and non zero if not.

*CMS_RecipientInfo_set0_key()* associates the symmetric key **key** of length **keylen** with the CMS_RecipientInfo structure **ri** , which must be of type CMS_RECIPINFO_KEK .

*CMS_RecipientInfo_decrypt()* attempts to decrypt CMS_RecipientInfo structure **ri** in structure **cms** . A key must have been associated with the structure first.

## Notes

The main purpose of these functions is to enable an application to lookup recipient keys using any appropriate technique when the simpler method of *CMS_decrypt()* is not appropriate.

In typical usage and application will retrieve all CMS_RecipientInfo structures using *CMS_get0_RecipientInfos()* and check the type of each using *CMS_RecpientInfo_type()* . Depending on the type the CMS_RecipientInfo structure can be ignored or its key identifier data retrieved using an appropriate function. Then if the corresponding secret or private key can be obtained by any appropriate means it can then associated with the structure and *CMS_RecpientInfo_decrypt()* called. If successful *CMS_decrypt()* can be called with a NULL key to decrypt the enveloped content.

## Return Values

*CMS_get0_RecipientInfos()* returns all CMS_RecipientInfo structures, or NULL if an error occurs.

*CMS_RecipientInfo_ktri_get0_signer_id()* , *CMS_RecipientInfo_set0_pkey()* , *CMS_RecipientInfo_kekri_get0_id()* , *CMS_RecipientInfo_set0_key()* and *CMS_RecipientInfo_decrypt()* return 1 for success or 0 if an error occurs.

*CMS_RecipientInfo_ktri_cert_cmp()* and *CMS_RecipientInfo_kekri_cmp()* return 0 for a successful comparison and non zero otherwise.

Any error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_decrypt](https://linux.die.net/man/3/cms_decrypt)** (3)

## History

These functions were first was added to OpenSSL 0.9.8

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKIDUdaiL-luzP3tPkoI5tw&pixel=true) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTV4f5xUXKOEkNdwtICryq7Bz1V_UrCHm3DFb8ub1MVYB_ijny96JRyoAQtlTlYBx_ifeqlKEmnWY6k0fTLck_XpvaUDQ)