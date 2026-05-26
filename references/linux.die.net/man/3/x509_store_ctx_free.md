---
title: x509_store_ctx_free(3) - Linux man page
source: "https://linux.die.net/man/3/x509_store_ctx_free"
---

# x509_store_ctx_free(3) - Linux man page

## Name

X509_STORE_CTX_new, X509_STORE_CTX_cleanup, X509_STORE_CTX_free, X509_STORE_CTX_init, X509_STORE_CTX_trusted_stack, X509_STORE_CTX_set_cert, X509_STORE_CTX_set_chain, X509_STORE_CTX_set0_crls, X509_STORE_CTX_get0_param, X509_STORE_CTX_set0_param, X509_STORE_CTX_set_default - X509_STORE_CTX initialisation

## Synopsis

```
#include <openssl/x509_vfy.h>

X509_STORE_CTX *X509_STORE_CTX_new(void);
void X509_STORE_CTX_cleanup(X509_STORE_CTX *ctx);
void X509_STORE_CTX_free(X509_STORE_CTX *ctx);

int X509_STORE_CTX_init(X509_STORE_CTX *ctx, X509_STORE *store,
                        X509 *x509, STACK_OF(X509) *chain);

void X509_STORE_CTX_trusted_stack(X509_STORE_CTX *ctx, STACK_OF(X509) *sk);

void   X509_STORE_CTX_set_cert(X509_STORE_CTX *ctx,X509 *x);
void   X509_STORE_CTX_set_chain(X509_STORE_CTX *ctx,STACK_OF(X509) *sk);
void   X509_STORE_CTX_set0_crls(X509_STORE_CTX *ctx, STACK_OF(X509_CRL) *sk);

X509_VERIFY_PARAM *X509_STORE_CTX_get0_param(X509_STORE_CTX *ctx);
void X509_STORE_CTX_set0_param(X509_STORE_CTX *ctx, X509_VERIFY_PARAM *param);
int X509_STORE_CTX_set_default(X509_STORE_CTX *ctx, const char *name);
```

## Description

These functions initialise an **X509_STORE_CTX** structure for subsequent use by *X509_verify_cert()* .

*X509_STORE_CTX_new()* returns a newly initialised **X509_STORE_CTX** structure.

*X509_STORE_CTX_cleanup()* internally cleans up an **X509_STORE_CTX** structure. The context can then be reused with an new call to *X509_STORE_CTX_init()* .

*X509_STORE_CTX_free()* completely frees up **ctx** . After this call **ctx** is no longer valid.

*X509_STORE_CTX_init()* sets up **ctx** for a subsequent verification operation. The trusted certificate store is set to **store** , the end entity certificate to be verified is set to **x509** and a set of additional certificates (which will be untrusted but may be used to build the chain) in **chain** . Any or all of the **store** , **x509** and **chain** parameters can be **NULL** .

*X509_STORE_CTX_trusted_stack()* sets the set of trusted certificates of **ctx** to **sk** . This is an alternative way of specifying trusted certificates instead of using an **X509_STORE** .

*X509_STORE_CTX_set_cert()* sets the certificate to be vertified in **ctx** to **x** .

*X509_STORE_CTX_set_chain()* sets the additional certificate chain used by **ctx** to **sk** .

*X509_STORE_CTX_set0_crls()* sets a set of CRLs to use to aid certificate verification to **sk** . These CRLs will only be used if CRL verification is enabled in the associated **X509_VERIFY_PARAM** structure. This might be used where additional "useful" CRLs are supplied as part of a protocol, for example in a PKCS#7 structure.

X509_VERIFY_PARAM * *X509_STORE_CTX_get0_param()* retrieves an intenal pointer to the verification parameters associated with **ctx** .

*X509_STORE_CTX_set0_param()* sets the intenal verification parameter pointer to **param** . After this call **param** should not be used.

*X509_STORE_CTX_set_default()* looks up and sets the default verification method to **name** . This uses the function *X509_VERIFY_PARAM_lookup()* to find an appropriate set of parameters from **name** .

## Notes

The certificates and CRLs in a store are used internally and should **not** be freed up until after the associated **X509_STORE_CTX** is freed. Legacy applications might implicitly use an **X509_STORE_CTX** like this:

```
X509_STORE_CTX ctx;
X509_STORE_CTX_init(&ctx, store, cert, chain);
```

this is **not** recommended in new applications they should instead do:

```
X509_STORE_CTX *ctx;
ctx = X509_STORE_CTX_new();
if (ctx == NULL)
      /* Bad error */
X509_STORE_CTX_init(ctx, store, cert, chain);
```

## Bugs

The certificates and CRLs in a context are used internally and should **not** be freed up until after the associated **X509_STORE_CTX** is freed. Copies should be made or reference counts increased instead.

## Return Values

*X509_STORE_CTX_new()* returns an newly allocates context or **NULL** is an error occurred.

*X509_STORE_CTX_init()* returns 1 for success or 0 if an error occurred.

*X509_STORE_CTX_get0_param()* returns a pointer to an **X509_VERIFY_PARAM** structure or **NULL** if an error occurred.

*X509_STORE_CTX_cleanup()* , *X509_STORE_CTX_free()* , *X509_STORE_CTX_trusted_stack()* , *X509_STORE_CTX_set_cert()* , *X509_STORE_CTX_set_chain()* , *X509_STORE_CTX_set0_crls()* and *X509_STORE_CTX_set0_param()* do not return values.

*X509_STORE_CTX_set_default()* returns 1 for success or 0 if an error occurred.

## See Also

**[x509_verify_cert](https://linux.die.net/man/3/x509_verify_cert)** (3) **[x509_verify_param_set_flags](https://linux.die.net/man/3/x509_verify_param_set_flags)** (3)

## History

*X509_STORE_CTX_set0_crls()* was first added to OpenSSL 1.0.0

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUm0lOlnjNJxoTOVoVQ902icFccwSo2yWJIYdqBxoHDyQTZRNQJNUzc-7z05YFqYWfs47JF_yHdlrPcH3a-iGzNzhVlInybJ4J7l63RgHxnd99-RBfdDuFkKDEJToYM0UYrHOWt5D2-5NSqXSN1YLti5YZBU4-NVxTBaDfAOmvoNnVrjZfVk3lT7DS82t8vyOabAz1HxLmUq5Ph2HnHPjlbk6TYAwkO9NHrTFq85evRSGzC6C6aTKdXOYumnyDusgkS3EophW2rYMM0HfbJUjkOZTAtu6dlWI7q33_1nZr6XSvgXEas0QznVHPg7KBNl1sXK1tKYwjtzyvsOV5Z7-Os4iCngvVBhE106nyNxQLiO3LIBYzZZQ4Dx1Z3_IqSR8gFOkThf7ja2vqeAW8KRyiwWGUNXkrJZB_4mrchSnUBZLcn9oc00iJuxNR6LR3l4A5boC1UBH6DucgGMhdbHMNHmXd187Ey73AddQegOnQGtaGVUUe2NTjHKWuNOv4dL3xqvmfH3pRRnfSrb1rBt98Qv3EfLIvs8B2C091ae3SipFsJQVWArz_nGfTIgpSe3Y1Bgbg5L0DwzuISVKLnNLwBN90e0uXblJMY6yTO-5sizGqrneE9SGykGUdGyNzJ3RjhPW84qB90ptXHs6U9X9YhEjrWQoqrEkwfj3cR9rrTfD_oom2pMd5g8eNtu0LfQ1DNjLtSojTnNEFN9cRY62dcimwfuz4LFS_wDK-aw5j0BmYfoqIAQRMplzjk6jzkVASRXHGOpKfDevmTosPCH-5As-WGuVhAMVaWU2aCxfwLK9KeryZUAKCgR6S0G35RLQG18XY-SMw9MqMK8SvI_iTrPxnh8xkc-DSxHLJ2gfAz0Br_o7xkfhC6LDVtuXpAt0_Ompb8JRk6x8MrbamprU2n3O10Tu-E-EuNw4RhP-BLh3EQOBBUFV5Vx3DvInDdpZIAkvDXPMc782YfX4imy1kjO439ftm7R7eDAcAQ4wCDbYdSReQZexkXx6xBI0DDav9krTWbIVurX2-yaq89E1CqTi871J6yt-RUTWwtMgevGylQdAGWhqImmGDmWNNahkTouMaVyWAazTauSBMy5hMkYVt9OcySCfdDvZVpmny7qAEeovfXyqFFlx5RFQxYfzdIzGsrRfkUqxtQlHaKLVVb4v5vntmcZdhb896in3WioNZH8pKLHvD0KfVDr7z5UnU8K3o851DFtGRU2tbslhtW6GNwRv61gF2f6-qqjZ9LROThVx43uUl_ZoJYg8A9LFPTPflaiffdXI1et3FujESjsJb7hxTng0lVThtgU9lCIajDFMiJLaaXpzZYHVFJo6UU-WZG1mAB4zXeL3CH-qd43U5KktLaioUAbTaF-gI2-fez1Y8Vju8TJ6JKWhIVP9kM2u1qCbjKGCpqSKFjuXSHnpEKkyuKQx-3qP47Q8HEGuFP38i14E4wsPxPhQfVImrH3Hg4SJhpaK1yS4016sp4TEcGLqQibWN3cm2o1fpkUT9EFg7xnWKA1GvM6IJZqKTtYA7ef-zgqTpNO1293Eq5XKK7dr9QFVBxzKyJr4YHgXk0DzNq_bsKcilxd0y2fEFxadwOTdET12bVJukSwXL-vB_rVkK5X8c621eaTxawB4RLKeBeESRNPJRNFEiPPsFPZh9swvCagf6g41E1Xcfb263ZrjnJ8Bj0veLz0-wWn38xZBCbzTB8Y8SZRzzG_LYH6_SRQV62LNlRt1g2nD7zoqx9LfaGZM9xJIC-OGKZ0vxO0Fq0Bsh6iV3BaSFUmQB9iB1UrN4NcZCaKgHrwkKTvY3JkZndBX9LtlApJLjzZr6fIr1ABobWWuumlXx1HKFMK4u_d7zg0tJzQPdBYvfU0JEWPvjkEB5faj0qy33lCmMpg77IaJBUOHn2iEHF618v5penFSXaiVkmqmTn_XgT2Gkj-9s3uwwfJ2yzM-WHAwgYPR1m-NCkZx0RWYS3N3sQmB51HsltxVmIF0Vv1vF9FT6VGB-r7wKeD_uT4ai_XNDHVyM8Uz5dgOk3MiMxumB6FN-VHU6x6m1ZQQA4_giEzYKCXVpa_y5-F7gSK4bvrK2qqhv78sydkSL60Vl8GSp6rcM-boH_KT0u0Sc9bU3UNAJGA78Ipmk9DmpR3uPboFXoPBw1o7BziKrrb2L-vcrN5g8ZyxNFgK3b6Zm2BmnFZdDtLqIzuvsUFBAdOpSiAEkv-U1V60vcQT2AnJ9qRIumzuM4wZGBA96rzqhK6GjqiPtP2_SGYXlhuDgaRb7qniJZaptYmh_-Xx-3HcxR-501XoIJICdEezvm8DItn_xFnAUzxxqkQA3Y-VU1cArqqrASn2osSZ1DfbcAEKO-eXYl5NLlmtsQdc5zXE9USNxDWMpGYKA2auOQUVX5QqEZgXiWasI6i97SEJwlj2dnPuzW7KRB3nfUKluZm2IstOhMw4v9Th92Lwn1sD3JjPd3ch_Y4AVH57eAugvXaHb1rvATAG3QstgPVSBuTdUFu_XObzvsEpg8d8MUBZdAzn9aVU3CGXApgyjTEJnGPGjKez1uqpUOp-U-4uhzAA1arkc9dJ646KbC4Q59V_wdiHkiy7y8VbhvtMSV7mb_q9AT3o1L8W5--91bYFUNVfJG_klXrNWHP8hUk_dskM9eKjSPN1v_-EBUDVgZCzAcav528Tm9QUI-kLR_hT3JO7NqBUSpBGfqcNZU_1RnmDp_SKG8KSfX-VBJi0sLBivdD9_DXSThqGKXeG06TUKDnOqGhQD9_A6UbCPeHu2ThFcBK7yAk1ddThVEtnac4L0vHLlugOWsbsiWyYjZrO28i5aauZNi2DCKWIiKunCvMDpEOnp8IFMkH2DmWA&opi=122715837)Learn moreReplayLearn more