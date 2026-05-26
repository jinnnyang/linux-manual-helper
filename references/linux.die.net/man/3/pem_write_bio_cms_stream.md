---
title: pem_write_bio_cms_stream(3) - Linux man page
source: "https://linux.die.net/man/3/pem_write_bio_cms_stream"
---

# pem_write_bio_cms_stream(3) - Linux man page

## Name

```
PEM_write_bio_CMS_stream - output CMS_ContentInfo structure in PEM format.
```

## Synopsis

```
#include <openssl/cms.h>
#include <openssl/pem.h>

int PEM_write_bio_CMS_stream(BIO *out, CMS_ContentInfo *cms, BIO *data, int flags);
```

## Description

*PEM_write_bio_CMS_stream()* outputs a CMS_ContentInfo structure in PEM format.

It is otherwise identical to the function *SMIME_write_CMS()* .

## Notes

This function is effectively a version of the *PEM_write_bio_CMS()* supporting streaming.

## Return Values

*PEM_write_bio_CMS_stream()* returns 1 for success or 0 for failure.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_sign](https://linux.die.net/man/3/cms_sign)** (3), **[cms_verify](https://linux.die.net/man/3/cms_verify)** (3), **[cms_encrypt](https://linux.die.net/man/3/cms_encrypt)** (3) **[cms_decrypt](https://linux.die.net/man/3/cms_decrypt)** (3), **[smime_write_cms](https://linux.die.net/man/3/smime_write_cms)** (3), **[i2d_cms_bio_stream](https://linux.die.net/man/3/i2d_cms_bio_stream)** (3)

## History

*PEM_write_bio_CMS_stream()* was added to OpenSSL 1.0.0