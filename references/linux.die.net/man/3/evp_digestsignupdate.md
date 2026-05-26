---
title: "evp_digestsignupdate(3): EVP signing functions - Linux man page"
source: "https://linux.die.net/man/3/evp_digestsignupdate"
---

# evp_digestsignupdate(3) - Linux man page

## Name

EVP_DigestSignInit, EVP_DigestSignUpdate, EVP_DigestSignFinal - EVP signing functions

## Synopsis

```
#include <openssl/evp.h>

int EVP_DigestSignInit(EVP_MD_CTX *ctx, EVP_PKEY_CTX **pctx,
                       const EVP_MD *type, ENGINE *e, EVP_PKEY *pkey);
int EVP_DigestSignUpdate(EVP_MD_CTX *ctx, const void *d, unsigned int cnt);
int EVP_DigestSignFinal(EVP_MD_CTX *ctx, unsigned char *sig, size_t *siglen);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-D3CqVvD1ZGEYTucUag50ILR5vHi02D4NFdKJeeoMvVmmweYjTa-txHZzT4JwRuA75I5DB6vjk1L0uDyEKyeeW4Ld1UUdaLhFlOXG72ytBDqPlblwY)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstT3FTkwU4cD3VodoWrTLwPgNAfSovSLF9KgpTIU3QKl3VsWHqZQbsNuk4vVDZkIXOZEOynvpPxuAZxU8t_aW6pgKOyj1UI9jMO6nXtkAfywOXKnRY-uxtn3TxO-s00TUqOoS8cMzaYIJkXxSv4alSxH1ZnK9Uc3ALG63-GgBmDW_egYfbJEK5o-VcE0AjQsR4BmiuufWvLg7-za38pM-X1n2WPqQ7QTl1v8UrgPU0tt3KuDsSLw2vM1HqDiV0Y-s1QDOHWA9qKt41uktgUvtFem1gJxax96ZTm3krhrWw10wMH7WaFIz4-YWSNCeBF0XWi7hvxINjy6sO0dLBqdMkU70DhuzJEIvgaMaL0fJjhABVjkA8qHh1NOEkfGyLncbctLnvLimC7UxlQlZIisWXzJ4psPBpADYKNQ4Z7zS7xrn7a6SvlgzjQKHPZWy9lqK4BQ15KLW0bhl0N2kfsBOEBUw13PIS2ejHQibornE-XBOKTAbOsOYiAWy7flO7uvD1rjF-1gNjut4_pPYrkToJ_ARdLmGW_EJNx-L26GuGQmO-_z76qj72bronzcs5MzI7yFNa6IiRkaTLewsl4EoO_eENTam53Q6Sn70VCm16qxqo8Y2eXt0ceV2IBYXstH87WVkHXshw-AL7VvcKiYuMH1U7ou6FuqgdMFDv4HEHuwxoKOKEMTvuquhOGg4XM7MFX5goqQ0CT9iV1v_llv9ARPV3c-HWDTTSYbpaeRL1iZkQn8FwrCbCe1iO2TYve1RTiBsL-G64xNj62Tg_efJNC4mDN9DGniUtvZdCMEzGWRe5BTaYkBHBX_svQ647lLtTanXjEESzXO9cvx5bJUj1wqagt65yfnBE3KY8czdB-cxujmeVwqhzIbjuS_srTgjSjvoqIlBuiqMPlrbPTpsALot3xPTnYsA_lq1tAqROwQV150Bqg0X8bAbRkCjm1sCAM51425LKlScIzJoa0UVrS0yigQj2vA2oR7SOy8RyRmf_MAdZWgJYjreMdAIKnUwrnmK5Xw7hfjDDP0MfNJ2BMJ3lmEjuWbFWv2j8WbkKyW6tzymHSAH_5nxaiVPyQM19za4suxRn26-52tCSdhBj09OEFPvRYVSw8dNpTJ7RGhQpjBLkeqnECHh33PnbeGPNFkJji3krUm_TWcVarShQ79rnPlUfYhlmyj5M-HQeUv3fF0bCSRbN9U0iIsxEANJys4wLCtyGjQ11Gei8f7pBX3REVlqGp6B7vDyimBvru-v8dG0YiDpidEPw3VUo6zTOWDhP0TkfL-wrA0bIzevX8Nrl7REJla1Ne4GrmxOYxTNnZtbkrs3fafHq_Mk9EGPfM2Gct0RaXCdLYpy53vgyZ8uJLBeyNTdVPUBUv6BPlBKgxVTV8Q85Mgl1kCJGpTo0wKNhoS5sYSszmOymiQQTuqKNW1mDy-Taxj81awIqpn2Px-JdKmaKdDSj2Hg7pbN9IDH8VlnbaIcxDhjsTWJThU_RlhxdXc-XwZ8voEc024R9tZCW8YuoDHzzLX8rgM-1AEe9Q9Vq9eOe2x2v7g3h9545BgpezQrM-OYWFSda5I4Bhun4n7ZZ-ZXXISDkEU0YSS9PGDQ2HuR5wKXykLrAT-LVxQD1YVTCG_-RRIAQkVvLYqz1zV5MQzT4QcWqr-IpwLAIh-0qGOcB1F7yeGs2PpjhsxJfEd2Ov4-gMyh07x7-z5x8ynQLHB4R8tfKF_2gsaVMK9xL1meIqLIYgRD6T4l09hNhHyMf9IRlRi07i8MrVaNu93smLkzAK2rdYt0sOfzBPfkM1Bhrb_w0QoXzYommAJ4BC8mNKCLbxD7LrPZMFea9332UFd4CEuGhkQcNM4aBD55VGSzYGwHEEKHd6MB-40C8BTci-h5PvEjV_Qg-ls7itF-lUFgJ1dlhC2Hyhv3zm4P4BfTiBxw&sai=AMfl-YS9dcNdBSGJfrMZwNaAq2FkGCfXWn0daGkKxfuqTyCKs4bVtam-LELB5DrrOlVB7oqNErowTC00jsF3-vSeZbGY0--r-_5XRrygxovLPZYiHEvRfIfah5W8hi-LfV11KlzPlILdy3-ys0ZXTQz6yfbiTcjypOVyyLtxY80Qp3SFTr_FQpOsmpWPGBIufloBSQC7SRofNSlmwihhePXpwU8gNcBvSJfcNxJXaEhMw5y2kCJ78J0QEb3JMJoJkkae2vLeQHQW9lILOEt4hMNDdVpeCL12gdLdW2ayBK1MHgXBNFkAYcLNaqp5bNqsg5i8zwkBIQ09mWySZablPNzy5oTXUhXV_j_3IkB-SOt9WUVIO1wHHyXxoZPZ2y5Hy07gvY3nRrUcX76YUYDoAmrj9cX5QKSu2N9_e6t6d2m_5PxovjXWwTuj-dbVHS_FAVxkUxZhcTMIn2Lh9f_lA8CAHglOVJfWLFGMeM53g7kanQXZgLFvtmGx_m_xJQ-LkdN-wSEzMnngKf6FNO_fOUdGsehrBXJYJI9a0N11yltv1AqpoXropBbNgwuktimgelcqvXorv_gCQwPKMsATn0Kq_z6V2VWN9PCK-vTNb05EoHnHL3aWWq39qfo2js13MkbQl5ZNRxCPHef3YrIgWfgYsDBEeSuo1m7yJMEkusnTxEZuQL57QC8HebJcJltiPOm1VD2b30EXZscOkFrElyf7Xez4bUW85-23MLhsX8XJIu4pEFpdYg25Jfa3cnxHSPybz9qzgULbavkTKPkB5xUrnn-lqdHIxwNtwjvFVz80-MxvkHCsR1RUjavvzcuNVLT0hjCDrsm-uN4Lct7qvMsvFeCYqLZp_mpQxygfw6BEssqq6mkd8LBZRnusW2tCPEVwkDI8XLOREHgzK12iB9NLZN6mzmLNFRgH1U0TQyc9xW5TMKk&sig=Cg0ArKJSzEYDYj-10bQL&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV-s1WXDXbsF0WomqDRXy6JHFR6YM2Ah67eThkboEAFsVLX4HWiYTw7Zts7IXj2-Cp-Pr5_frMNCxplDVRag9voALDlneX-2fjCPozz8fR5aQUKkOw5N2DbCsY2TZmIO_F85JlgKPFBbxkih-DtqUONI5G2aRu4zL-4UubdyL43ArlLFPXNgPcsbhcsTN0kbH9B2tOX5bG0WY5T6_-DLV7lVDwi91kMWFMChCuMJ3dkOkCCqfLlEYRMFTbqg8yMkcccdozrfl6Rv13p0Wf_XGkA_AtP0aci_IzgfTnwWv4gRdkoHopcN0Ysn3sNMYV_X7rRuaiReTNrOSrUcKnzTuqEl75QCBoUKeOVLK3JakFtGB_Xpc3tOEzS9I07_kAN-UY2UVf1rXZ4QhAtuCo1Ar3y8TMG8w8UFn3R95-_GYRcOKcfThg7fDrQhFWGGLUwA55u_ns_CDfSUKaIlT8UViFvCJogKKznrfIohG8h_wMmjxHrJw1ikDnIv0Sic0v5-pyVoAgq8Cdoo8qMRXLgeFiW5MKpYx9itj9bKIxTaiRI3ZmTvk08OhTjYz3CuepbjbKzYyGlhz7i-XfJgFWr7VbY1snsMTfEcOQuhichMiYeaKyqfSofI__qQJ5CXR8UU9fokNruJghbDf23LYqmv718xJ147F7RYiN1yeSb4TvVw5h63RT-71hiGKamDHhYILvmFBBxtl-HBoEfDkbMeqO4OGxxFevP5KLza39a3ehUBbHZOVAA93-Q8KVH6U2wMP7MrTKzC8dvDvT9JNKMNPSdsbYvEEGSUq0ntHriRvfrNbr-InqCcvS7dlCp6cGU5OcaVZ9Xam_PlmH_Yu1f6wZGFoFnNh_tyC9scaXpHD1dgG3Nbxwe3VI9KMWIqTxWIvDBExb3boW6-8n-JJI6NtypngD0Zw-aN-3xKh70a6zIGLKdMZqXPtWnyCs9VHbJe80s9Hy8gumLIZdbEGXwYt-dGO5kwbUT-k3iEI-7rEzJwIfFrrRB-EUa2HbGrG8XkHwW6NJJQatKOpHu_0yb5Wl-njiQ0S0QlnEsfH4iP3czFFkqWgZ29YLKwEn-McmoaLcFnbW9RK97dius4Wn2L5zKbJfrXlng-tYKMsw4hFFYS1GGUmrS_JmpdaVrvfLXYMIlVnfRDrXXJzKbhGeH4DzPVwic0BrLRyCxVoeLPdWtCGhzjRj8i8puqG5dyogaHVYj5Q7BGK3hEH9feih-OM4a6HGr5K-F4e7kd0kPgPlU0PrrqVX58Z5UfXzDrWzQ_Be4K3X7p19-Qmbr03A5GJUeO3AX_VqSaU5oeg2wX86LaBcGWIcLI4wHWAgQoX_RSGiJd4r_6XLe_FfzA_C32yKLqvFdMnFJ2O3hnuptIYexhk7cIUE4FU5q5kPjMgEyUIkgLCiKpr2IByQqtGtQ4rmFUc9OYWHQ5UG0wScjEwWobKt4g4YuRaP43smD8YYChh8VsOguzU0rDYPVELsxZLHvg3uRdT1hH_3SRM-wsxLwWDQp4fh7zjsUuJz--mcsSXMTO7I6XQ12_AFakPf4hq6NhfIbY212zEnBNDv-uRVkO9AdFzAGaZjjVxNHqlH7ZWxqe5L7SWCa7fD87M8NkLKrSbw51IZ4d5RcyVvD0i8Bww2GCPjSd-N5p5ukg9WhDg8vRr5mTFcA-Uxl61LLugwPTav8gpGmnzElptskN_4UczKmXVZNh83JoBGVEKIMDWlb3vEqjJzZ5lMg1Zvp66wGD5ld6PVlH2dj6x8SviG_qcKF_r-7qtRc2uny_wJ60EFs-5Ex0tkw3u0WhFsrqIqGkP7wzkPp_NQ3MGu2yZb21SXVi6lPI2glnVJWb9a-tvfsUCg127WrRMqwjw24OTA7L-xhEIjGLbIbsXYtwCA4uOaNCQjd-cbU3JZZMrpzgQC3wXHqs3NPBXmavR8BZ1HscNk7yCYfU-05DZD8zP7duSlFQMgZTdEB_GxvXy6o1hPCyVJaA-ylJu7ONOfeP7dst8i12QckDik4FuDvX_wqFNNZ-IIVLHY8ZeH-OPM8wgZvSVQcjMHvJGNnSiDwVf9SVgPKwEiadV7jVyl9To-aap8xKWAdk-JWPpFR7aoONOt7hMHC0a6M8T4PHtysv8HkNaN4IJC0bXiVkfQPAHqbTR7VAcZaR4imGiDP-ofg3gvGZqa8hqEqeEQvql_WEP-zPofYE0x0kvrBBMPRnm-0hqukKU9JMVdSxP94Gek59ZFwVsz0nERDseNhwljvOABf7Rx9my1BVcGRJ2yEOza16IjrUGSHe9YxP53GBcmKR1gEKL6tuQs18S7PjMXCxERZvjri5SFVMZWa4X5WlGZ-K4xymLDBxYXSXeEO-ra4MIkodNujGLeboawP2XH8KeR-1br9k7g9qOSU0A)

The EVP signature routines are a high level interface to digital signatures.

*EVP_DigestSignInit()* sets up signing context **ctx** to use digest **type** from ENGINE **impl** and private key **pkey** . **ctx** must be initialized with *EVP_MD_CTX_init()* before calling this function. If **pctx** is not NULL the EVP_PKEY_CTX of the signing operation will be written to ***pctx** : this can be used to set alternative signing options.

*EVP_DigestSignUpdate()* hashes **cnt** bytes of data at **d** into the signature context **ctx** . This function can be called several times on the same **ctx** to include additional data. This function is currently implemented usig a macro.

*EVP_DigestSignFinal()* signs the data in **ctx** places the signature in **sig** . If **sig** is **NULL** then the maximum size of the output buffer is written to the **siglen** parameter. If **sig** is not **NULL** then before the call the **siglen** parameter should contain the length of the **sig** buffer, if the call is successful the signature is written to **sig** and the amount of data written to **siglen** .

## Return Values

*EVP_DigestSignInit() EVP_DigestSignUpdate()* and *EVP_DigestSignaFinal()* return 1 for success and 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.

The error codes can be obtained from **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## Notes

The **EVP** interface to digital signatures should almost always be used in preference to the low level interfaces. This is because the code then becomes transparent to the algorithm used and much more flexible.

In previous versions of OpenSSL there was a link between message digest types and public key algorithms. This meant that "clone" digests such as *EVP_dss1()* needed to be used to sign using SHA1 and DSA . This is no longer necessary and the use of clone digest is now discouraged.

For some key types and parameters the random number generator must be seeded or the operation will fail.

The call to *EVP_DigestSignFinal()* internally finalizes a copy of the digest context. This means that calls to *EVP_DigestSignUpdate()* and *EVP_DigestSignFinal()* can be called later to digest and sign additional data.

Since only a copy of the digest context is ever finalized the context must be cleaned up after use by calling *EVP_MD_CTX_cleanup()* or a memory leak will occur.

The use of *EVP_PKEY_size()* with these functions is discouraged because some signature operations may have a signature length which depends on the parameters set. As a result *EVP_PKEY_size()* would have to return a value which indicates the maximum possible signature for any set of parameters.

## See Also

**[evp_digestverifyinit](https://linux.die.net/man/3/evp_digestverifyinit)** (3), **[evp_digestinit](https://linux.die.net/man/3/evp_digestinit)** (3), **[err](https://linux.die.net/man/3/err)** (3), **[evp](https://linux.die.net/man/3/evp)** (3), **[hmac](https://linux.die.net/man/3/hmac)** (3), **[md2](https://linux.die.net/man/3/md2)** (3), **[md5](https://linux.die.net/man/3/md5)** (3), **[mdc2](https://linux.die.net/man/3/mdc2)** (3), **[ripemd](https://linux.die.net/man/3/ripemd)** (3), **[sha](https://linux.die.net/man/3/sha)** (3), **[dgst](https://linux.die.net/man/1/dgst)** (1)

## History

*EVP_DigestSignInit()* , *EVP_DigestSignUpdate()* and *EVP_DigestSignFinal()* were first added to OpenSSL 1.0.0.