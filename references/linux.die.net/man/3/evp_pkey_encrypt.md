---
title: evp_pkey_encrypt(3) - Linux man page
source: "https://linux.die.net/man/3/evp_pkey_encrypt"
---

# evp_pkey_encrypt(3) - Linux man page

## Name

EVP_PKEY_encrypt_init, EVP_PKEY_encrypt - encrypt using a public key algorithm

## Synopsis

```
#include <openssl/evp.h>

int EVP_PKEY_encrypt_init(EVP_PKEY_CTX *ctx);
int EVP_PKEY_encrypt(EVP_PKEY_CTX *ctx,
                       unsigned char *out, size_t *outlen,
                       const unsigned char *in, size_t inlen);
```

## Description

The *EVP_PKEY_encrypt_init()* function initializes a public key algorithm context using key **pkey** for an encryption operation.

The *EVP_PKEY_encrypt()* function performs a public key encryption operation using **ctx** . The data to be encrypted is specified using the **in** and **inlen** parameters. If **out** is **NULL** then the maximum size of the output buffer is written to the **outlen** parameter. If **out** is not **NULL** then before the call the **outlen** parameter should contain the length of the **out** buffer, if the call is successful the encrypted data is written to **out** and the amount of data written to **outlen** .

## Notes

After the call to *EVP_PKEY_encrypt_init()* algorithm specific control operations can be performed to set any appropriate parameters for the operation.

The function *EVP_PKEY_encrypt()* can be called more than once on the same context if several operations are performed using the same parameters.

## Return Values

*EVP_PKEY_encrypt_init()* and *EVP_PKEY_encrypt()* return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.

## Example

Encrypt data using OAEP (for RSA keys):

```
#include <openssl/evp.h>
#include <openssl/rsa.h>

EVP_PKEY_CTX *ctx;
unsigned char *out, *in;
size_t outlen, inlen;
EVP_PKEY *key;
/* NB: assumes key in, inlen are already set up
 * and that key is an RSA public key
 */
ctx = EVP_PKEY_CTX_new(key);
if (!ctx)
       /* Error occurred */
if (EVP_PKEY_encrypt_init(ctx) <= 0)
       /* Error */
if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_OAEP_PADDING) <= 0)
       /* Error */

/* Determine buffer length */
if (EVP_PKEY_encrypt(ctx, NULL, &outlen, in, inlen) <= 0)
       /* Error */

out = OPENSSL_malloc(outlen);

if (!out)
       /* malloc failure */

if (EVP_PKEY_encrypt(ctx, out, &outlen, in, inlen) <= 0)
       /* Error */

/* Encrypted data is outlen bytes written to buffer out */
```

## See Also

**[evp_pkey_ctx_new](https://linux.die.net/man/3/evp_pkey_ctx_new)** (3), **[evp_pkey_decrypt](https://linux.die.net/man/3/evp_pkey_decrypt)** (3), **[evp_pkey_sign](https://linux.die.net/man/3/evp_pkey_sign)** (3), **[evp_pkey_verify](https://linux.die.net/man/3/evp_pkey_verify)** (3), **[evp_pkey_verifyrecover](https://linux.die.net/man/3/evp_pkey_verifyrecover)** (3), **[evp_pkey_derive](https://linux.die.net/man/3/evp_pkey_derive)** (3)

## History

These functions were first added to OpenSSL 1.0.0.

## Referenced By

**[evp_pkey_ctx_ctrl](https://linux.die.net/man/3/evp_pkey_ctx_ctrl)** (3), **[evp_pkey_keygen](https://linux.die.net/man/3/evp_pkey_keygen)** (3)