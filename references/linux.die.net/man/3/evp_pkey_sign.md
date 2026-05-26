---
title: evp_pkey_sign(3) - Linux man page
source: "https://linux.die.net/man/3/evp_pkey_sign"
---

# evp_pkey_sign(3) - Linux man page

## Name

EVP_PKEY_sign_init, EVP_PKEY_sign - sign using a public key algorithm

## Synopsis

```
#include <openssl/evp.h>

int EVP_PKEY_sign_init(EVP_PKEY_CTX *ctx);
int EVP_PKEY_sign(EVP_PKEY_CTX *ctx,
                       unsigned char *sig, size_t *siglen,
                       const unsigned char *tbs, size_t tbslen);
```

## Description

The *EVP_PKEY_sign_init()* function initializes a public key algorithm context using key **pkey** for a signing operation.

The *EVP_PKEY_sign()* function performs a public key signing operation using **ctx** . The data to be signed is specified using the **tbs** and **tbslen** parameters. If **sig** is **NULL** then the maximum size of the output buffer is written to the **siglen** parameter. If **sig** is not **NULL** then before the call the **siglen** parameter should contain the length of the **sig** buffer, if the call is successful the signature is written to **sig** and the amount of data written to **siglen** .

## Notes

After the call to *EVP_PKEY_sign_init()* algorithm specific control operations can be performed to set any appropriate parameters for the operation.

The function *EVP_PKEY_sign()* can be called more than once on the same context if several operations are performed using the same parameters.

## Return Values

*EVP_PKEY_sign_init()* and *EVP_PKEY_sign()* return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.

## Example

Sign data using RSA with PKCS#1 padding and SHA256 digest:

```
#include <openssl/evp.h>
#include <openssl/rsa.h>

EVP_PKEY_CTX *ctx;
unsigned char *md, *sig;
size_t mdlen, siglen;
EVP_PKEY *signing_key;
/* NB: assumes signing_key, md and mdlen are already set up
 * and that signing_key is an RSA private key
 */
ctx = EVP_PKEY_CTX_new(signing_key);
if (!ctx)
       /* Error occurred */
if (EVP_PKEY_sign_init(ctx) <= 0)
       /* Error */
if (EVP_PKEY_CTX_set_rsa_padding(ctx, RSA_PKCS1_PADDING) <= 0)
       /* Error */
if (EVP_PKEY_CTX_set_signature_md(ctx, EVP_sha256()) <= 0)
       /* Error */

/* Determine buffer length */
if (EVP_PKEY_sign(ctx, NULL, &siglen, md, mdlen) <= 0)
       /* Error */

sig = OPENSSL_malloc(siglen);

if (!sig)
       /* malloc failure */

if (EVP_PKEY_sign(ctx, sig, &siglen, md, mdlen) <= 0)
       /* Error */

/* Signature is siglen bytes written to buffer sig */
```

## See Also

**[evp_pkey_ctx_new](https://linux.die.net/man/3/evp_pkey_ctx_new)** (3), **[evp_pkey_encrypt](https://linux.die.net/man/3/evp_pkey_encrypt)** (3), **[evp_pkey_decrypt](https://linux.die.net/man/3/evp_pkey_decrypt)** (3), **[evp_pkey_verify](https://linux.die.net/man/3/evp_pkey_verify)** (3), **[evp_pkey_verifyrecover](https://linux.die.net/man/3/evp_pkey_verifyrecover)** (3), **[evp_pkey_derive](https://linux.die.net/man/3/evp_pkey_derive)** (3)

## History

These functions were first added to OpenSSL 1.0.0.

## Referenced By

**[evp_pkey_ctx_ctrl](https://linux.die.net/man/3/evp_pkey_ctx_ctrl)** (3), **[evp_pkey_get_default_digest_nid](https://linux.die.net/man/3/evp_pkey_get_default_digest_nid)** (3), **[evp_pkey_keygen](https://linux.die.net/man/3/evp_pkey_keygen)** (3)