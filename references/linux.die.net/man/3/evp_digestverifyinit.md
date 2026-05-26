---
title: evp_digestverifyinit(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/evp_digestverifyinit"
---

# evp_digestverifyinit(3) - Linux man page

## Name

EVP_DigestVerifyInit, EVP_DigestVerifyUpdate, EVP_DigestVerifyFinal - EVP signature verification functions

## Synopsis

```
#include <openssl/evp.h>

int EVP_DigestVerifyInit(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                       const EVP_MD *type, ENGINE *e, EVP_PKEY *pkey);
int EVP_DigestVerifyUpdate(EVP_MD_CTX *ctx, const void *d, unsigned int cnt);
int EVP_DigestVerifyFinal(EVP_MD_CTX *ctx, unsigned char *sig, size_t siglen);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI2N2eQknpz4ebkR5xiQLLE&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSpJiU6WSuxlS6CBp2ReuWXYZbDOD9om3uImUtxQc8GzGK43bPvQnPP_I6zJM1tqi-kzusXi9twtiHA6EnfrsRNAEL76w)

The EVP signature routines are a high level interface to digital signatures.

*EVP_DigestVerifyInit()* sets up verification context **ctx** to use digest **type** from ENGINE **impl** and public key **pkey** . **ctx** must be initialized with *EVP_MD_CTX_init()* before calling this function. If **pctx** is not NULL the EVP_PKEY_CTX of the verification operation will be written to ***pctx** : this can be used to set alternative verification options.

*EVP_DigestVerifyUpdate()* hashes **cnt** bytes of data at **d** into the verification context **ctx** . This function can be called several times on the same **ctx** to include additional data. This function is currently implemented using a macro.

*EVP_DigestVerifyFinal()* verifies the data in **ctx** against the signature in **sig** of length **siglen** .

## Return Values

*EVP_DigestVerifyInit()* and *EVP_DigestVerifyUpdate()* return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.

Unlike other functions the return value 0 from *EVP_DigestVerifyFinal()* only indicates that the signature did not not verify successfully (that is tbs did not match the original data or the signature was of invalid form) it is not an indication of a more serious error.

The error codes can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## Notes

The **EVP** interface to digital signatures should almost always be used in preference to the low level interfaces. This is because the code then becomes transparent to the algorithm used and much more flexible.

In previous versions of OpenSSL there was a link between message digest types and public key algorithms. This meant that "clone" digests such as *EVP_dss1()* needed to be used to sign using SHA1 and DSA . This is no longer necessary and the use of clone digest is now discouraged.

For some key types and parameters the random number generator must be seeded or the operation will fail.

The call to *EVP_DigestVerifyFinal()* internally finalizes a copy of the digest context. This means that calls to *EVP_VerifyUpdate()* and *EVP_VerifyFinal()* can be called later to digest and verify additional data.

Since only a copy of the digest context is ever finalized the context must be cleaned up after use by calling *EVP_MD_CTX_cleanup()* or a memory leak will occur.

## See Also

**[evp_digestsigninit](https://linux.die.net/man/3/evp_digestsigninit)** (3), **[evp_digestinit](https://linux.die.net/man/3/evp_digestinit)** (3), **[err](https://linux.die.net/man/3/err)** (3), **[evp](https://linux.die.net/man/3/evp)** (3), **[hmac](https://linux.die.net/man/3/hmac)** (3), **[md2](https://linux.die.net/man/3/md2)** (3), **[md5](https://linux.die.net/man/3/md5)** (3), **[mdc2](https://linux.die.net/man/3/mdc2)** (3), **[ripemd](https://linux.die.net/man/3/ripemd)** (3), **[sha](https://linux.die.net/man/3/sha)** (3), **[dgst](https://linux.die.net/man/1/dgst)** (1)

## History

*EVP_DigestVerifyInit()* , *EVP_DigestVerifyUpdate()* and *EVP_DigestVerifyFinal()* were first added to OpenSSL 1.0.0.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEI2N2eQknpz4ebkR5xiQLLE&pixel=true) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSLtP2rMSt8pHSq60LLqML5b92WLiVaYVZvry309A-ZLo9UEcvntIQ5AlKVW7r5WTnWpiyYqnViv1qsHmpfVPdda70TYQ)