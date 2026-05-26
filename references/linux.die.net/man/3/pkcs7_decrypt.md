---
title: pkcs7_decrypt(3) - Linux man page
source: "https://linux.die.net/man/3/pkcs7_decrypt"
---

# pkcs7_decrypt(3) - Linux man page

## Name

PKCS7_decrypt - decrypt content from a PKCS#7 envelopedData structure

## Synopsis

```
#include <openssl/pkcs7.h>

int PKCS7_decrypt(PKCS7 *p7, EVP_PKEY *pkey, X509 *cert, BIO *data, int flags);
```

## Description

*PKCS7_decrypt()* extracts and decrypts the content from a PKCS#7 envelopedData structure. **pkey** is the private key of the recipient, **cert** is the recipients certificate, **data** is a BIO to write the content to and **flags** is an optional set of flags.

## Notes

*OpenSSL_add_all_algorithms()* (or equivalent) should be called before using this function or errors about unknown algorithms will occur.

Although the recipients certificate is not needed to decrypt the data it is needed to locate the appropriate (of possible several) recipients in the PKCS#7 structure.

The following flags can be passed in the **flags** parameter.

If the **PKCS7_TEXT** flag is set MIME headers for type **text/plain** are deleted from the content. If the content is not of type **text/plain** then an error is returned.

## Return Values

*PKCS7_decrypt()* returns either 1 for success or 0 for failure. The error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## Bugs

*PKCS7_decrypt()* must be passed the correct recipient key and certificate. It would be better if it could look up the correct key and certificate from a database.

The lack of single pass processing and need to hold all data in memory as mentioned in *PKCS7_sign()* also applies to *PKCS7_verify()* .

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[pkcs7_encrypt](https://linux.die.net/man/3/pkcs7_encrypt)** (3)

## History

*PKCS7_decrypt()* was added to OpenSSL 0.9.5

## Referenced By

**[i2d_pkcs7_bio_stream](https://linux.die.net/man/3/i2d_pkcs7_bio_stream)** (3), **[pem_write_bio_pkcs7_stream](https://linux.die.net/man/3/pem_write_bio_pkcs7_stream)** (3), **[smime_read_pkcs7](https://linux.die.net/man/3/smime_read_pkcs7)** (3), **[smime_write_pkcs7](https://linux.die.net/man/3/smime_write_pkcs7)** (3)