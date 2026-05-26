---
title: "dsa_do_sign(3): raw DSA signature operations - Linux man page"
source: "https://linux.die.net/man/3/dsa_do_sign"
---

# dsa_do_sign(3) - Linux man page

## Name

DSA_do_sign, DSA_do_verify - raw DSA signature operations

## Synopsis

```
#include <openssl/dsa.h>

DSA_SIG *DSA_do_sign(const unsigned char *dgst, int dlen, DSA *dsa);

int DSA_do_verify(const unsigned char *dgst, int dgst_len,
            DSA_SIG *sig, DSA *dsa);
```

## Description

*DSA_do_sign()* computes a digital signature on the **len** byte message digest **dgst** using the private key **dsa** and returns it in a newly allocated **DSA_SIG** structure.

**[dsa_sign_setup](https://linux.die.net/man/3/dsa_sign_setup)** (3) may be used to precompute part of the signing operation in case signature generation is time-critical.

*DSA_do_verify()* verifies that the signature **sig** matches a given message digest **dgst** of size **len** . **dsa** is the signer's public key.

## Return Values

*DSA_do_sign()* returns the signature, NULL on error. *DSA_do_verify()* returns 1 for a valid signature, 0 for an incorrect signature and -1 on error. The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[dsa](https://linux.die.net/man/3/dsa)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[dsa_sig_new](https://linux.die.net/man/3/dsa_sig_new)** (3), **[dsa_sign](https://linux.die.net/man/3/dsa_sign)** (3)

## History

*DSA_do_sign()* and *DSA_do_verify()* were added in OpenSSL 0.9.3.