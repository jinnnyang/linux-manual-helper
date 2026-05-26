---
title: "evp(3): high-level cryptographic functions - Linux man page"
source: "https://linux.die.net/man/3/evp"
---

# evp(3) - Linux man page

## Name

evp - high-level cryptographic functions

## Synopsis

```
#include <openssl/evp.h>
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/11045688286173416208)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CTUZBw1kCauvvFqD1s8IPlITfiQXn-9uEhwG22aTcgBUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE2AFP0HoHzViPIYCkRsk8vBW9qFTh7FsYZtlT09nWc5nGMuISuMrqIErPkHUvmUCJE_c2Nj2fkZd-px0FnpRiVyVdEpKJOA3a2OxnKqepk1MJ06hgiFMKs-Lyx9D58tA5x52_H-suw9y4eX9hK1kkzXUMIf83Er9dOQZRP6G3qBQtSFwxgYFJTXRQ6sYvyx-pY0EZVR2Hzo4SMJiobkLd2_II16_3l-EW2fLFqQC52F_DO-Y8xa0kGYGBY7ff26kvY4FwVnVDRI3rtVdcGyNbvzPGIPSw_Oz49hjABJPml7TRBYgF3pPPkVegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljIwrTxpbKUA7EJBTuOFnP_Kz-ACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwij4rXxpbKUAxWg-kwCHRTCN1HwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQJD7QBIKMTg2Mjc3OTY0MhgBshgJEgKLTxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIq9218aWylAMVoPpMAh0UwjdREAEYASAAEgL1R_D_BwE&num=1&cid=CAQS9QEABaugfT25Sm3drxp8IQBFPg7017U0sZFfxXMTxDWE7mXNX_OtxJ5RIuoMEgLjFvu8RdfSHiKOjPNOCKvTtZtZVd00jIo80Vx7Uj7VUT-2s_PwVSET6CCxQ458KWc99Z3g9zrVVi01xFY6OHpfI35o3iBRKZscN-vO9hIufKHPxvHQcQ8EbFcDQYEstzoXSS_XmP7gsPTUTVCHAzfSVQuDw6tTpfcHgaTRvK1JaDsyT2HMr7wGos7hZ382oFjLGNjOSV6DAvtsV7U9rL-iLtY7LIIp5vTlTZbF_Y6tF7QdGV19qo6g9ef3PRMGNWljKaIndvi9LBgB&sig=AOD64_1w9GeuCID_lwe33aqZjwTzzG94gw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/advanced-military-vert/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193651405587%26utm_campaign%3D23390833118%26utm_content%3D789431127993%26utm_term%3D%26camp_name%3D%26asn%3D%26gad_source%3D5%26gad_campaignid%3D23390833118%26gclid%3DEAIaIQobChMIq9218aWylAMVoPpMAh0UwjdREAEYASAAEgL1R_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjjMH03kUfyAh2OYrPOFtn4vtc9d7Ax9erNizXpK41BVgSsnlVZJsxg4lfK_CghuH4PCvONU3JEvDCjZUM0NTbddLDdWGntotYF5ipN7yNUFVuyWA5SpHwk64cv8U8WlzRLLVI5iHx0sj2scYVT8BfAnfUBhtPe6qjfnYD8OuoZMwry0dVJydCVyfUumoqVeNZmY6OzFfZZ36GH4evwzLgeWyH7FZDyjOBO-6tm12Oa2icVWqcybLn7myJdJRcM9NPUetQkvF2524NjEPvfjtjK0VMv0uqKd9WuNfpjmzFcCkOcxc7dtlyE1RJh9kLoby87AvHQMO5oJHvQmrvU0qk28Dpxo23-Xd2OQ-VAEmDQTe-LW6_q-eGjhE8AcewJMLVzAI9dggPaOFJJ4K65tH4yiO2QYrgOnynCqjDd-1IobOFLtBLiGRI-m-1d3j3s2NFr1f8iGJVuQ7I06Ki4ESZJnxcUnTy7kyIdNCizYPpPPYBmPZ6TEPIXNgT-DHiWf7YxIZw0PR-FbaTMKn06DCDQWzguucsXKpWDGkTXk4dmmXx7hHFixgpr4FUgYYwfv_7Q7biCyJ_RFrZ9huFRXt-mNM7p9WVX5c1gm401DLqr5AGK1mp_A-obESUu9GEak5i9gmqkDspMDdWyi44SbvqhGYHMgklZDQlSlwJ10eT_FDU8HrleGvenv_MTN3wEO7Gi1R0yr9I0rpo4tgvl0P0aPqsmOoEB1Ebce7fIsnGKwC0jpw0OoTf1AHaPfrWXUSJ7GxIa23uGsJ947n0JTk1KoQe5Fy7dsEoZXNyxyBQ_x_xiUYGUEVXcd8IrS3TQJHO9l9Q5R9JS43cmTpKpu7cueIHsHQsVyFLB8VGMpfKr7_psmFX_U-xbAfOG5fPYSUywSSo9yPDlQtip8URvU9MTQbTzeegbiEZV_mMZBjkfsXso3pl64gRnzmWz3--Zjw2Ni9RO1yCHGIZaTDE_fUAXO5rcye04ocw9oW1vFFq63hz1JZ5hseoGsTjtNSKNQ3QW42YEuSImPOvMA9RClBWzp4--OAcZKA60LJcI5eMY2SmprtJ343TCO3V_Cx5StPhOytotPD-ZZAiilUlqIssEKUjmB-Ibn3XTOK1otkaRNb_uUwa5qjKJRie8D-7OFm_8C2ztluRDiNBlEI6fddOhffxeY419IPkWZgHidgDOTbuQLNiHFdsIhDgcUJmeobwQNJ59cCs_qrX7W__FHY9jz0Zu9smVXd5FxKmVPbBzy53a8PCuyPCzq5MsuKWHS5kp6qVT5iDuYs5zPnpLkchsiUL7VLtyZ6utqUt2R4FGZXGM5tAFf8YXWRw2-X2zZImxqHAEHrXnuf4SI9d6tzjNW-yAV7Lh1khhUJC8X6LWAip1oqInd4yFHdxb60CLMMIB96DaGn1A7pfT9yROnI_GZ6UyvaJ6bEgRYvp3pOBZOreoOmrOy-uOD5URjfpSO7BAN9Xx3Cc7xWsXWSuZ2_SZ7opWDMmAThUw7_HDUqAN6eTeVm6pcipSlYm1fjA8GKoUE0CjR-DEBZx8ezYNJbidrhqck_P7WfunJpIltVBqd3dzhUsB4G2V_KM28NS4EXmYxY3xQFz0MhcMelnwxm-571RjNnmebsb0Q1mu8-U88EquCEFAV_n0lG0qmWevACUj1sFVdsVDdka0vh_GZaOqQMqtSOZ_c4HFGjPRrXMk9Vs6PTe3aFjDMUdDw9HmtVDBEy1aixismursEU2cHwgUnjtzf397nm1EU-208xjp9NcZeQsM9muUJ9J4uTVNHaqk8nlDbDWBRjO2HLnBjchZ4csgJucGBizsKfnTSYHpM-jb-4_K6re_lYyipMivvxVGxTpQUXROSH9LPW805HQWkA8cbwYLf-V0gdagcZI45m1ePDzojH99yeuB5BpfJjYybwhPLdYly0Bh303ZuPdEhbgkE-dMO5uZyJeLER62wUQg3DZB0d7P3Ob4O4XmMjfC_sYaMxVNeRtZ90tC9vGvkrVLh1kfLrpHAkbodM_VjkVYUbPdECxb1fPwQ97-bZWoe0Sayhz4xvbRbf9GPzdQcC14_mNyaZe3wUObYIfqOOaVNCG5zROqf4aEnoEOUMsPrM2Pak-vqmwB3JnOIHPZAixXaJ3HmpywASbKQ4iu0e1irMqdXBGyU48BP4m7IEGHYEUCWWwJaa-wmTer6o1jEXFTJl1EQHR8FVd31JA0-aoZakKXMUSdvxKdoOTdBSHaI55oaEf9Y85OC2kSijrdylvt_mj4NYPvhff3CwdUdZJbZ1OPZegMpXa4k4vvjsrmUdgPdFN3gc-atWmuXMfXdJrEuyxJD3JBlrlxhRSRD2HCPajzNQa6u4WuI4BwWWspBVeYMKLvYjVT1xgrjvSEvPJgCMdY11zFKai2qUAHqUScsl8UUbxCzWa99ejwmkJhCoHBELPUHlmTOd8BTXJpA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRmZUL0wMyl8hj_glhLwJaR8Rcx-W1OeM16hSdNm0hSi2xWAh_f4brwOU57wYf4Zk45AnuSZYSM1gxbn8KDiifpiULELg)

The EVP library provides a high-level interface to cryptographic functions.

**EVP_Seal** *...* and **EVP_Open** *...* provide public key encryption and decryption to implement digital "envelopes".

The **EVP_Sign** *...* and **EVP_Verify** *...* functions implement digital signatures.

Symmetric encryption is available with the **EVP_Encrypt** *...* functions. The **EVP_Digest** *...* functions provide message digests.

The **EVP_PKEY** *...* functions provide a high level interface to asymmetric algorithms.

Algorithms are loaded with **[openssl_add_all_algorithms](https://linux.die.net/man/3/openssl_add_all_algorithms)** (3).

All the symmetric algorithms (ciphers), digests and asymmetric algorithms (public key algorithms) can be replaced by ENGINE modules providing alternative implementations. If ENGINE implementations of ciphers or digests are registered as defaults, then the various EVP functions will automatically use those implementations automatically in preference to built in software implementations. For more information, consult the **[engine](https://linux.die.net/man/3/engine)** (3) man page.

Although low level algorithm specific functions exist for many algorithms their use is discouraged. They cannot be used with an ENGINE and ENGINE versions of new algorithms cannot be accessed using the low level functions. Also makes code harder to adapt to new algorithms and some options are not cleanly supported at the low level and some operations are more efficient using the high level interface.

## See Also

**[evp_digestinit](https://linux.die.net/man/3/evp_digestinit)** (3), **[evp_encryptinit](https://linux.die.net/man/3/evp_encryptinit)** (3), **[evp_openinit](https://linux.die.net/man/3/evp_openinit)** (3), **[evp_sealinit](https://linux.die.net/man/3/evp_sealinit)** (3), **[evp_signinit](https://linux.die.net/man/3/evp_signinit)** (3), **[evp_verifyinit](https://linux.die.net/man/3/evp_verifyinit)** (3), **[openssl_add_all_algorithms](https://linux.die.net/man/3/openssl_add_all_algorithms)** (3), **[engine](https://linux.die.net/man/3/engine)** (3)

## Referenced By

**[des](https://linux.die.net/man/3/des)** (3), **[evp_bytestokey](https://linux.die.net/man/3/evp_bytestokey)** (3), **[evp_digestsigninit](https://linux.die.net/man/3/evp_digestsigninit)** (3), **[evp_digestverifyinit](https://linux.die.net/man/3/evp_digestverifyinit)** (3), **[hmac](https://linux.die.net/man/3/hmac)** (3)