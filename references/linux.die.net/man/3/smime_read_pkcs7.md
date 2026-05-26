---
title: "smime_read_pkcs7(3): parse S/MIME message - Linux man page"
source: "https://linux.die.net/man/3/smime_read_pkcs7"
---

# smime_read_pkcs7(3) - Linux man page

## Name

SMIME_read_PKCS7 - parse S/MIME message.

## Synopsis

```
#include <openssl/pkcs7.h>

PKCS7 *SMIME_read_PKCS7(BIO *in, BIO **bcont);
```

## Description

*SMIME_read_PKCS7()* parses a message in S/MIME format.

**in** is a BIO to read the message from.

If cleartext signing is used then the content is saved in a memory bio which is written to ***bcont** , otherwise ***bcont** is set to **NULL** .

The parsed PKCS#7 structure is returned or **NULL** if an error occurred.

## Notes

If ***bcont** is not **NULL** then the message is clear text signed. ***bcont** can then be passed to *PKCS7_verify()* with the **PKCS7_DETACHED** flag set.

Otherwise the type of the returned structure can be determined using *PKCS7_type()* .

To support future functionality if **bcont** is not **NULL *bcont** should be initialized to **NULL** . For example:

```
BIO *cont = NULL;
PKCS7 *p7;

p7 = SMIME_read_PKCS7(in, &cont);
```

## Bugs

The MIME parser used by *SMIME_read_PKCS7()* is somewhat primitive. While it will handle most S/MIME messages more complex compound formats may not work.

The parser assumes that the PKCS7 structure is always base64 encoded and will not handle the case where it is in binary format or uses quoted printable format.

The use of a memory BIO to hold the signed content limits the size of message which can be processed due to memory restraints: a streaming single pass option should be available.

## Return Values

*SMIME_read_PKCS7()* returns a valid **PKCS7** structure or **NULL** is an error occurred. The error can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **PKCS7_type** (3) **SMIME_read_PKCS7** (3), **[pkcs7_sign](https://linux.die.net/man/3/pkcs7_sign)** (3), **[pkcs7_verify](https://linux.die.net/man/3/pkcs7_verify)** (3), **[pkcs7_encrypt](https://linux.die.net/man/3/pkcs7_encrypt)** (3) **[pkcs7_decrypt](https://linux.die.net/man/3/pkcs7_decrypt)** (3)

## History

*SMIME_read_PKCS7()* was added to OpenSSL 0.9.5