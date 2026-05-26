---
title: cms_decrypt(3) - Linux man page
source: "https://linux.die.net/man/3/cms_decrypt"
---

# cms_decrypt(3) - Linux man page

## Name

```
CMS_decrypt - decrypt content from a CMS envelopedData structure
```

## Synopsis

```
#include <openssl/cms.h>

int CMS_decrypt(CMS_ContentInfo *cms, EVP_PKEY *pkey, X509 *cert, BIO *dcont, BIO *out, unsigned int flags);
```

## Description

*CMS_decrypt()* extracts and decrypts the content from a CMS EnvelopedData structure. **pkey** is the private key of the recipient, **cert** is the recipient's certificate, **out** is a BIO to write the content to and **flags** is an optional set of flags.

The **dcont** parameter is used in the rare case where the encrypted content is detached. It will normally be set to NULL .

## Notes

*OpenSSL_add_all_algorithms()* (or equivalent) should be called before using this function or errors about unknown algorithms will occur.

Although the recipients certificate is not needed to decrypt the data it is needed to locate the appropriate (of possible several) recipients in the CMS structure. If **cert** is set to NULL all possible recipients are tried.

It is possible to determine the correct recipient key by other means (for example looking them up in a database) and setting them in the CMS structure in advance using the CMS utility functions such as *CMS_set1_pkey()* . In this case both **cert** and **pkey** should be set to NULL .

To process KEKRecipientInfo types *CMS_set1_key()* or *CMS_RecipientInfo_set0_key()* and *CMS_ReceipientInfo_decrypt()* should be called before *CMS_decrypt()* and **cert** and **pkey** set to NULL .

The following flags can be passed in the **flags** parameter.

If the **CMS_TEXT** flag is set MIME headers for type **text/plain** are deleted from the content. If the content is not of type **text/plain** then an error is returned.

## Return Values

*CMS_decrypt()* returns either 1 for success or 0 for failure. The error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## Bugs

The lack of single pass processing and the need to hold all data in memory as mentioned in *CMS_verify()* also applies to *CMS_decrypt()* .

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[cms_encrypt](https://linux.die.net/man/3/cms_encrypt)** (3)

## History

*CMS_decrypt()* was added to OpenSSL 0.9.8

## Referenced By

**[cms_add1_recipient_cert](https://linux.die.net/man/3/cms_add1_recipient_cert)** (3), **[cms_recipientinfo_type](https://linux.die.net/man/3/cms_recipientinfo_type)** (3), **[i2d_cms_bio_stream](https://linux.die.net/man/3/i2d_cms_bio_stream)** (3), **[pem_write_bio_cms_stream](https://linux.die.net/man/3/pem_write_bio_cms_stream)** (3), **[smime_read_cms](https://linux.die.net/man/3/smime_read_cms)** (3), **[smime_write_cms](https://linux.die.net/man/3/smime_write_cms)** (3)