---
title: cms_final(3) - Linux man page
source: "https://linux.die.net/man/3/cms_final"
---

# cms_final(3) - Linux man page

## Name

```
CMS_final - finalise a CMS_ContentInfo structure
```

## Synopsis

```
#include <openssl/cms.h>

int CMS_final(CMS_ContentInfo *cms, BIO *data, BIO *dcont, unsigned int flags);
```

## Description

*CMS_final()* finalises the structure **cms** . It's purpose is to perform any operations necessary on **cms** (digest computation for example) and set the appropriate fields. The parameter **data** contains the content to be processed. The **dcont** parameter contains a BIO to write content to after processing: this is only used with detached data and will usually be set to NULL .

## Notes

This function will normally be called when the **CMS_PARTIAL** flag is used. It should only be used when streaming is not performed because the streaming I/O functions perform finalisation operations internally.

## Return Values

*CMS_final()* returns 1 for success or 0 for failure.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_sign](https://linux.die.net/man/3/cms_sign)** (3), **[cms_encrypt](https://linux.die.net/man/3/cms_encrypt)** (3)

## History

*CMS_final()* was added to OpenSSL 0.9.8

## Referenced By

**[cms_add1_recipient_cert](https://linux.die.net/man/3/cms_add1_recipient_cert)** (3), **[cms_signerinfo_sign](https://linux.die.net/man/3/cms_signerinfo_sign)** (3)