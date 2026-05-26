---
title: cms_verify_receipt(3) - Linux man page
source: "https://linux.die.net/man/3/cms_verify_receipt"
---

# cms_verify_receipt(3) - Linux man page

## Name

```
CMS_verify_receipt - verify a CMS signed receipt
```

## Synopsis

```
#include <openssl/cms.h>

int CMS_verify_receipt(CMS_ContentInfo *rcms, CMS_ContentInfo *ocms, STACK_OF(X509) *certs, X509_STORE *store, unsigned int flags);
```

## Description

*CMS_verify_receipt()* verifies a CMS signed receipt. **rcms** is the signed receipt to verify. **ocms** is the original SignedData structure containing the receipt request. **certs** is a set of certificates in which to search for the signing certificate. **store** is a trusted certificate store (used for chain verification).

**flags** is an optional set of flags, which can be used to modify the verify operation.

## Notes

This functions behaves in a similar way to *CMS_verify()* except the flag values **CMS_DETACHED** , **CMS_BINARY** , **CMS_TEXT** and **CMS_STREAM** are not supported since they do not make sense in the context of signed receipts.

## Return Values

*CMS_verify_receipt()* returns 1 for a successful verification and zero if an error occurred.

The error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_sign_receipt](https://linux.die.net/man/3/cms_sign_receipt)** (3), **[cms_verify](https://linux.die.net/man/3/cms_verify)** (3),

## History

*CMS_verify_receipt()* was added to OpenSSL 0.9.8

## Referenced By

**[cms_receiptrequest_get0_values](https://linux.die.net/man/3/cms_receiptrequest_get0_values)** (3)