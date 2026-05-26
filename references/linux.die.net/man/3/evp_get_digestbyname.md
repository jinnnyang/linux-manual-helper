---
title: "evp_get_digestbyname(3): EVP digest routines - Linux man page"
source: "https://linux.die.net/man/3/evp_get_digestbyname"
---

# evp_get_digestbyname(3) - Linux man page

## Name

EVP_MD_CTX_init, EVP_MD_CTX_create, EVP_DigestInit_ex, EVP_DigestUpdate, EVP_DigestFinal_ex, EVP_MD_CTX_cleanup, EVP_MD_CTX_destroy, EVP_MAX_MD_SIZE, EVP_MD_CTX_copy_ex, EVP_MD_CTX_copy, EVP_MD_type, EVP_MD_pkey_type, EVP_MD_size, EVP_MD_block_size, EVP_MD_CTX_md, EVP_MD_CTX_size, EVP_MD_CTX_block_size, EVP_MD_CTX_type, EVP_md_null, EVP_md2, EVP_md5, EVP_sha, EVP_sha1, EVP_sha224, EVP_sha256, EVP_sha384, EVP_sha512, EVP_dss, EVP_dss1, EVP_mdc2, EVP_ripemd160, EVP_get_digestbyname, EVP_get_digestbynid, EVP_get_digestbyobj - EVP digest routines

## Synopsis

```
#include <openssl/evp.h>

void EVP_MD_CTX_init(EVP_MD_CTX *ctx);
EVP_MD_CTX *EVP_MD_CTX_create(void);

int EVP_DigestInit_ex(EVP_MD_CTX *ctx, const EVP_MD *type, ENGINE *impl);
int EVP_DigestUpdate(EVP_MD_CTX *ctx, const void *d, size_t cnt);
int EVP_DigestFinal_ex(EVP_MD_CTX *ctx, unsigned char *md,
       unsigned int *s);

int EVP_MD_CTX_cleanup(EVP_MD_CTX *ctx);
void EVP_MD_CTX_destroy(EVP_MD_CTX *ctx);

int EVP_MD_CTX_copy_ex(EVP_MD_CTX *out,const EVP_MD_CTX *in);

int EVP_DigestInit(EVP_MD_CTX *ctx, const EVP_MD *type);
int EVP_DigestFinal(EVP_MD_CTX *ctx, unsigned char *md,
       unsigned int *s);

int EVP_MD_CTX_copy(EVP_MD_CTX *out,EVP_MD_CTX *in);

#define EVP_MAX_MD_SIZE (16+20) /* The SSLv3 md5+sha1 type */

#define  EVP_MD_type (e)                 ((e)->type)
#define  EVP_MD_pkey_type (e)            ((e)->pkey_type)
#define  EVP_MD_size (e)                 ((e)->md_size)
#define  EVP_MD_block_size (e)           ((e)->block_size)

#define  EVP_MD_CTX_md (e)               (e)->digest)
#define  EVP_MD_CTX_size (e)             EVP_MD_size((e)->digest)
#define  EVP_MD_CTX_block_size (e)       EVP_MD_block_size((e)->digest)
#define  EVP_MD_CTX_type (e)             EVP_MD_type((e)->digest)

const EVP_MD *EVP_md_null(void);
const EVP_MD *EVP_md2(void);
const EVP_MD *EVP_md5(void);
const EVP_MD *EVP_sha(void);
const EVP_MD *EVP_sha1(void);
const EVP_MD *EVP_sha224(void);
const EVP_MD *EVP_sha256(void);
const EVP_MD *EVP_sha384(void);
const EVP_MD *EVP_sha512(void);
const EVP_MD *EVP_dss(void);
const EVP_MD *EVP_dss1(void);
const EVP_MD *EVP_mdc2(void);
const EVP_MD *EVP_ripemd160(void);

const EVP_MD *EVP_get_digestbyname(const char *name);
#define  EVP_get_digestbynid (a) EVP_get_digestbyname( OBJ_nid2sn (a))
#define  EVP_get_digestbyobj (a) EVP_get_digestbynid( OBJ_obj2nid (a))
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C2fTXf1sCat_ZEOOYjeYP4eir4QPSqLOEhwG20pb45hUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE7QFP0PzVPvop1zn0ffmWtgT2bQrkLowA8sbOauCc1wQcLxOYsmFtWFLRFDRqMUyJpzIplDmSQFuaU8HA-z6zzcENst0OVvABJ07-sqZnZOTrQ0bLVyCQUzrthfwPyO7HxT08C72DVpxI865ROAlPR1u-aTryKu5WKk1PwXZWc7QSk9AbWprhpYf4qSzU5LY2U6sAsPLTBePdtlmKKYIVXCS-y4RO_kB2z_4YD45sx6TmDXojgrVVG9IzMJx796QN5f7HnFqG-spAv0vnL4xVrUj_q-mVoamsyfvhYiYXWdz9pR1p7MsQU5K9OLaSTPzABNzo5pbZBYgFhI7P1legBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliy_4rFp7KUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwiBmovFp7KUAxVjTMMGHWH0KjzwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAIPDsQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIn5WLxaeylAMVY0zDBh1h9Co8EAEYASAAEgIJ4PD_BwE&num=1&cid=CAQS5AEABaugffd3aHrMRGWtUCvDnqIZMeak5GSSG3ZSsQQl4TFK2poyQOLR36IlwCruEdlMSVoAcNfSO8zd3u0HPhSCNBFY9eAAoUIb2M87dpCcr1ftI9U0AV70S8g_F67BLHmhjcIhykB0qbPpotNkCyeIsIE4EtYHSVtPfYQSaPsf6eN-WZTUHa4Falftk9EFfiIlp2Y79kJEp4Ty52hBmAHE9t8wTncN1kEfunucg3s8wqPWeUhLz5t29dpz8s-ZvhU_lOwZbDhQKi3t48Wcz_DQzm6nDBYUx47h5XoJ5dJy-EvIij4YAQ&sig=AOD64_3JRnAEzVft_ROSmK9RCsRgQzIiJw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737269340%26utm_campaign%3D23535535876%26utm_content%3D805129866607%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIn5WLxaeylAMVY0zDBh1h9Co8EAEYASAAEgIJ4PD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVW-r1XAYugsfD3o7wfD6nhy2ryR5JJvtMZ-D57ZIunUagz0iMIYcNjfMBwEHoJlqX_zDUWpUK4MLKx73Vd29L_bJYe6NICf0XQRbTjwqVtDrDJuzstbhgS-KkQkTDmp3XdMh8lsYGOkz6J9AlD1TTYCC4ctwfksKh-dNSkgDgRGD3BDgEsb-rjx-BW2cO7A4n8tRcaY0Pg2rasZJks3a-jmWM1M0yjWZeZR1cj74WmVt4aEu41l2RvITwophWuFWYnRkGkpMyWzKVa0XgM9kqfpzjtGZ_4rPkDglwyFXBCvQkLtwEM5-Oi_yC0APy2xHkqZx4hVgHqhKMGKvkB-3se2uqWzLwKZFlevBC89eu_c1OGXSL8EbwPsd4o_SvjR4HdPPLjDzPm7XZM8V3jzPnf4ITAqUsTMLajRGHK_wm0D5MvdMiHHTkcbu_7RGGBrhASGvZiPZJcgKxq1M5GKdwXwQNzUncGhl9KdXx4MMc5vIRajMfGf6Vaq_s2F5lBgDUSCThqspGi7IlvGRz_J03t8kreW01bETJ7kfRmV-Uef2k7a-0JP0FNsxzJ4wz7PR5caumiP0GzuHi8RtH-cc2i08net2nISIbxZU4m3BeCChJg6sjEiElJVaKshLqwgV3lZ04E1PQZROfRv9GV9B6ssqw0tsRh2zKMPJrmhF93K-uTVyFbrWYwtXwrqvt01PIcPlm23OyH3KwnZ7tpHQRPHfMSZLgnt9WlNlkcyj8Cf3cbclxT_IV1dJuvfav9OiHBJmM-7AgSELQRCUOFfZG3nRlScEHuOk58iB3P6khJJZ3pQEqc6OGfJ606iAgVBS2wTuhopLwicbMFte5ECfmc7dALQrI5X7VsVZF7nsDFmyKzU97YXGTFZKH6npSkYlbhixZvOffIDUqn_YdS0Dlxadd2r1nnPt4R4Ho90l0CBy4V0GwWscV_bnfgCTnIz4KB5klPwR9AAsuwlHyhD5oKwGuAdDDyXJhgfV0Ws9HAY7XRQD9BpnMGM6dvdwd0TQ-ePIv7-ly1z6j7N5zyPOnT701i0eWFXNla4KhjL9sGeIMmMBkQmJRhAgoQLNTT0DglkOrBeMP1YXdG-ztgUPZhGmCi90puDby_Iz-4RwMKwesNzcGuTM2YjyzEnwi-sYZ6JhgXexjB00tGP8yyuxxVojL_QsBPwGCBxPhklrYfKlv3z4t8AOJZ1ddDPLc2wto0mhRCnVyZXAzuYyid7pHDH0hHB8aA0y3wvs5ZtEP_w60cFtg5TYA0f1rh1LYZwMFVsGJmOblCw1rN2R1MB30f7dmy9AeocSNfMyanKr-906dUgVV6Nhzl1uRqV0Dyeha2l0V9BI4k8fkFVh8Bp_VTFjdp6mtUYWyYzdCxZvP9-OGgmlq6BuF7PpCgkWdY7BoAC65uEK4rlfXBuSE9dlbmFkE0fDN6Az_M_nXil6Z2n_FUJE48F5onKK64JwOkmVs2-6WokU_1ha9eiFlF0r6hDhMyJEJVd8h8h92Q09iMP6ddrk6e0ImmyGMLkC1CyAUBTBENoxcJyhkWlNuJREOhtGlcpMyRYP6oRMQJ3zHhYBdRUqoRzyoIPAUpCU7yOAU68P6CPSMza5FMwdWqKc8h39Cm6DF682Q0a4qNyvzFVn-A1qpbwUPgCiaEP2ZG-_btAxmYGGMkFPKDt-KwGrKZE7TmIvXu0k7lVFdcL3bQGJClJ9lMzMGl87tboLNfZ2Go7wX3nt4PpsZoEIkIZbNpgbhq9LUyr-1gnNxyiRca--wUEdbeRFxBHMV3PfHZcb_el_Qhx-Xd19ElxkKyni0S_d99HHKTjwHrwr-HM4XrObZGwWa0EqLNJRgHed0ouZkSfH6W8QR-HaziA-ovArsqZpRnmXp-loryuYA76FGbuJ_bOEacChN2DJlsL0EMKDEALqd5MvKR_BXYRpesnt3F4_NcMF4yhc_NaWdWOnHwDXNZYhCy6C-vun4XoKeEDhocZWKv3orjqpdSMV8QbE73qSwP8PEeyIpY3yIssJaLYBY0bXfiN-6SoinlVPxX3S1Ic-kS4UY12cjiYg6FulvULj2zrGD4qlftt5JwSAabr4SNOaRTQPQZDQJtn6EXHxNqGlH-l_PrqUVbLPU51HrMUawNJNHb6xLwQlG2uLdPTJMDaqtf-RbYUuNrqdUYVb7bcfN7cSkHEVDA4T-eal7_6G-DWT9alcGSCG6rAq2dimoQVxg19qavV3zOmj3xGA10lUB73JoylXt971Ar8JChrec_dIJ4OAhFmCd9nBm83NDAqyMPee2dollypfNPw1jsFN2cUTqEqA1oMN0ZZlt-kKBHc8liRTrBtPWcT18D5QflyY7Nf-H8PI3wq0Uy4WE_T7K31BPkzGw-70xFuhp5Hqbtykd1drlUbu-JIPL8Kjj-idKPEolnXn9qIXpoc3P8JPUMYdQXIcWK2f4R5Z4KFUFkgtacFApxBd27CgxFmThS0F0JpqX-tBlWGmZGUcM79w-Pg0FLSQlTgDf0QGXrxzw1JwrrVspdgtVCZhXIbz_wQJPkUUDLpwXYy8hiFxkhOqZbnBHTaVabEt2AOxoO62VbxO4349Q9M31xYcmIzoadX9n3-niuRtLPo4B_pOZ7rjJVEX0H5Q_fIk0nSVUzyvqi7u4h6Wp4_XxA8_qK_rIZPQL1kWKZiurPcwAsSeGSk9GJjQr4BBjqByusf2wDsYe3KYfiyK7LbW0Lxs9jb_Xu3akVdig3VjyiOrZVesaxuxHoOmySCXJfBBfdx8cbOIlN6Q&opi=122715837)

The EVP digest routines are a high level interface to message digests.

*EVP_MD_CTX_init()* initializes digest context **ctx** .

*EVP_MD_CTX_create()* allocates, initializes and returns a digest context.

*EVP_DigestInit_ex()* sets up digest context **ctx** to use a digest **type** from ENGINE **impl** . **ctx** must be initialized before calling this function. **type** will typically be supplied by a function such as *EVP_sha1()* . If **impl** is NULL then the default implementation of digest **type** is used.

*EVP_DigestUpdate()* hashes **cnt** bytes of data at **d** into the digest context **ctx** . This function can be called several times on the same **ctx** to hash additional data.

*EVP_DigestFinal_ex()* retrieves the digest value from **ctx** and places it in **md** . If the **s** parameter is not NULL then the number of bytes of data written (i.e. the length of the digest) will be written to the integer at **s** , at most **EVP_MAX_MD_SIZE** bytes will be written. After calling *EVP_DigestFinal_ex()* no additional calls to *EVP_DigestUpdate()* can be made, but *EVP_DigestInit_ex()* can be called to initialize a new digest operation.

*EVP_MD_CTX_cleanup()* cleans up digest context **ctx** , it should be called after a digest context is no longer needed.

*EVP_MD_CTX_destroy()* cleans up digest context **ctx** and frees up the space allocated to it, it should be called only on a context created using *EVP_MD_CTX_create()* .

*EVP_MD_CTX_copy_ex()* can be used to copy the message digest state from **in** to **out** . This is useful if large amounts of data are to be hashed which only differ in the last few bytes. **out** must be initialized before calling this function.

*EVP_DigestInit()* behaves in the same way as *EVP_DigestInit_ex()* except the passed context **ctx** does not have to be initialized, and it always uses the default digest implementation.

*EVP_DigestFinal()* is similar to *EVP_DigestFinal_ex()* except the digest context **ctx** is automatically cleaned up.

*EVP_MD_CTX_copy()* is similar to *EVP_MD_CTX_copy_ex()* except the destination **out** does not have to be initialized.

*EVP_MD_size()* and *EVP_MD_CTX_size()* return the size of the message digest when passed an **EVP_MD** or an **EVP_MD_CTX** structure, i.e. the size of the hash.

*EVP_MD_block_size()* and *EVP_MD_CTX_block_size()* return the block size of the message digest when passed an **EVP_MD** or an **EVP_MD_CTX** structure.

*EVP_MD_type()* and *EVP_MD_CTX_type()* return the NID of the OBJECT IDENTIFIER representing the given message digest when passed an **EVP_MD** structure. For example EVP_MD_type( *EVP_sha1()* ) returns **NID_sha1** . This function is normally used when setting ASN1 OIDs.

*EVP_MD_CTX_md()* returns the **EVP_MD** structure corresponding to the passed **EVP_MD_CTX** .

*EVP_MD_pkey_type()* returns the NID of the public key signing algorithm associated with this digest. For example *EVP_sha1()* is associated with RSA so this will return **NID_sha1WithRSAEncryption** . This "link" between digests and signature algorithms may not be retained in future versions of OpenSSL.

*EVP_md2()* , *EVP_md5()* , *EVP_sha()* , *EVP_sha1()* , *EVP_sha224()* , *EVP_sha256()* , *EVP_sha384()* , *EVP_sha512()* , *EVP_mdc2()* and *EVP_ripemd160()* return **EVP_MD** structures for the MD2 , MD5 , SHA , SHA1 , SHA224 , SHA256 , SHA384 , SHA512 , MDC2 and RIPEMD160 digest algorithms respectively. The associated signature algorithm is RSA in each case.

*EVP_dss()* and *EVP_dss1()* return **EVP_MD** structures for SHA and SHA1 digest algorithms but using DSS ( DSA ) for the signature algorithm. Note: there is no need to use these pseudo-digests in OpenSSL 1.0.0 and later, they are however retained for compatibility.

*EVP_md_null()* is a "null" message digest that does nothing: i.e. the hash it returns is of zero length.

*EVP_get_digestbyname()* , *EVP_get_digestbynid()* and *EVP_get_digestbyobj()* return an **EVP_MD** structure when passed a digest name, a digest NID or an ASN1_OBJECT structure respectively. The digest table must be initialized using, for example, *OpenSSL_add_all_digests()* for these functions to work.

## Return Values

*EVP_DigestInit_ex()* , *EVP_DigestUpdate()* and *EVP_DigestFinal_ex()* return 1 for success and 0 for failure.

*EVP_MD_CTX_copy_ex()* returns 1 if successful or 0 for failure.

*EVP_MD_type()* , *EVP_MD_pkey_type()* and *EVP_MD_type()* return the NID of the corresponding OBJECT IDENTIFIER or NID_undef if none exists.

*EVP_MD_size()* , *EVP_MD_block_size()* , **EVP_MD_CTX_size** (e), *EVP_MD_size()* , *EVP_MD_CTX_block_size()*

and *EVP_MD_block_size()* return the digest or block size in bytes.
*EVP_md_null()* , *EVP_md2()* , *EVP_md5()* , *EVP_sha()* , *EVP_sha1()* , *EVP_sha224()* , *EVP_sha256()* , *EVP_sha384()* , *EVP_sha512()* , *EVP_dss()* , *EVP_dss1()* , *EVP_mdc2()* and *EVP_ripemd160()* return pointers to the corresponding EVP_MD structures.

*EVP_get_digestbyname()* , *EVP_get_digestbynid()* and *EVP_get_digestbyobj()* return either an **EVP_MD** structure or NULL if an error occurs.

## Notes

The **EVP** interface to message digests should almost always be used in preference to the low level interfaces. This is because the code then becomes transparent to the digest used and much more flexible.

SHA1 is the digest of choice for new applications. The other digest algorithms are still in common use.

For most applications the **impl** parameter to *EVP_DigestInit_ex()* will be set to NULL to use the default digest implementation.

The functions *EVP_DigestInit()* , *EVP_DigestFinal()* and *EVP_MD_CTX_copy()* are obsolete but are retained to maintain compatibility with existing code. New applications should use *EVP_DigestInit_ex()* , *EVP_DigestFinal_ex()* and *EVP_MD_CTX_copy_ex()* because they can efficiently reuse a digest context instead of initializing and cleaning it up on each call and allow non default implementations of digests to be specified.

In OpenSSL 0.9.7 and later if digest contexts are not cleaned up after use memory leaks will occur.

## Example

This example digests the data "Test Message\n" and "Hello World\n", using the digest name passed on the command line.

```
#include <stdio.h>
#include <openssl/evp.h>

main(int argc, char *argv[])
{
EVP_MD_CTX mdctx;
const EVP_MD *md;
char mess1[] = "Test Message\n";
char mess2[] = "Hello World\n";
unsigned char md_value[EVP_MAX_MD_SIZE];
int md_len, i;

OpenSSL_add_all_digests();

if(!argv[1]) {
       printf("Usage: mdtest digestname\n");
        exit (1);
}

md = EVP_get_digestbyname(argv[1]);

if(!md) {
       printf("Unknown message digest %s\n", argv[1]);
        exit (1);
}

EVP_MD_CTX_init(&mdctx);
EVP_DigestInit_ex(&mdctx, md, NULL);
EVP_DigestUpdate(&mdctx, mess1, strlen(mess1));
EVP_DigestUpdate(&mdctx, mess2, strlen(mess2));
EVP_DigestFinal_ex(&mdctx, md_value, &md_len);
EVP_MD_CTX_cleanup(&mdctx);

printf("Digest is: ");
for(i = 0; i < md_len; i++) printf("%02x", md_value[i]);
printf("\n");
}
```

## See Also

**[evp](https://linux.die.net/man/3/evp)** (3), **[hmac](https://linux.die.net/man/3/hmac)** (3), **[md2](https://linux.die.net/man/3/md2)** (3), **[md5](https://linux.die.net/man/3/md5)** (3), **[mdc2](https://linux.die.net/man/3/mdc2)** (3), **[ripemd](https://linux.die.net/man/3/ripemd)** (3), **[sha](https://linux.die.net/man/3/sha)** (3), **[dgst](https://linux.die.net/man/1/dgst)** (1)

## History

*EVP_DigestInit()* , *EVP_DigestUpdate()* and *EVP_DigestFinal()* are available in all versions of SSLeay and OpenSSL.

*EVP_MD_CTX_init()* , *EVP_MD_CTX_create()* , *EVP_MD_CTX_copy_ex()* , *EVP_MD_CTX_cleanup()* , *EVP_MD_CTX_destroy()* , *EVP_DigestInit_ex()* and *EVP_DigestFinal_ex()* were added in OpenSSL 0.9.7.

*EVP_md_null()* , *EVP_md2()* , *EVP_md5()* , *EVP_sha()* , *EVP_sha1()* , *EVP_dss()* , *EVP_dss1()* , *EVP_mdc2()* and *EVP_ripemd160()* were changed to return truely const EVP_MD * in OpenSSL 0.9.7.

The link between digests and signing algorithms was fixed in OpenSSL 1.0 and later, so now *EVP_sha1()* can be used with RSA and DSA , there is no need to use *EVP_dss1()* any more.

OpenSSL 1.0 and later does not include the MD2 digest algorithm in the default configuration due to its security weaknesses.