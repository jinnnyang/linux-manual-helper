---
title: "sysfs(2): file system type info - Linux man page"
source: "https://linux.die.net/man/2/sysfs"
---

# sysfs(2) - Linux man page

## Name

sysfs - get file system type information

## Synopsis

**int sysfs(int** *option* **, const char *** *fsname* **);**

**int sysfs(int** *option* **, unsigned int** *fs_index* **, char *** *buf* **);**

**int sysfs(int** *option* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BlDEmwt-YqqQTcNQptvZ_hDTO1wEGtlfW1imM0MCtHtePtLv8VoSIJ6z576VlrA64a77pK7kf4Y9Xs74dJj7XlrgJuoPk7cVkSd7BQP_wK-1DLUdU)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssY02EInMxQE3regJg5iMqZ8yuiRL5co-qtSlC8-VUikyxkl5jFQNU3JlUn_KKjbiZlzgxfGlFmbqxcWXwDDhA9is1JfSWrpo6xqqOzdadu7tfkOicq_Yu0OPe46w_g-thY9AHF3AOYeShcHB6Pnt_h7MZMLDdzG34u3GqURc_YZO-FQ-rlmW-dkodZn2XvWClGdlYsYVWVtRo-77TR_4FNCKL0JPyHJ9jHtc8epx30VB1BZEwoXXqmgvp88YYFeBftomh3f_sBAqBcXW5q_cdTccId-R8AHButtNsC62QUkDEyLExqi9I14444mJmKbAkj93P3VVz_z85vjPgoUyifGQM52vO_VjspIbMF4oWe0wv6bEFOcZnc-1Z8nEzaLyVE8WKEFq2JLjsuir5RncsQAr-kQ8EFnf18-L6LFy-Rw4fgEfCsEd4KqVl2kL7shkOkYKjG_Svb4CixnbQOqry5W7sLpfj0LVu0I34oacgvMCIowilH7MRLFRRz2Uj51bXCXgHRUZT9HY1OqiopZLEETFgXYymuT8G7MWaVE-mchM8NrrV3_QoKKck-L7Bo1JWWGOq2A_pRxgIexq8RVrd2DLy7S1r0TtU6SFHt0UKmvcMhiEGVbmoYoCpJlS0NW0KbUp6AuUzlWhUyClAik0Xw8aI2W2eW6Od7qC3mJxsZ2A4IBEZz6vi_TdHztbx7oNCt265atemsiXFQeKqhF9bUMZosfGSBosokR07WTKfQHbhkcZKwTR9BVkxjZHvMc0y2zr21dNNLCSgxUvGxljZKI3BHpVigXC6WOoEnPVM5XOcF_dlhef-2ud75NBGPL9t2tSLAX82QOd_FGsaRZI2YlP_WtzrFmjXjK0svT_Hl3cGQBrq5Jlv5lGK_4eS3mgRHfAB-NMJPhnDfTMZjjl-3o-ubKmNn4fPnv6mchItw8piQe5jvJJjdZ4QXbHoKx4_5nrB7ILuZplSbJye0Ptj6rjGW0R4E80xbnHdkY7ZqgfS97ikhctmqzbXxbCFNGytDNE31OfI6yrz83c-2ZBqY4-1kqicP38ohnb8RHqn9SUQOUkb4GrZhTZ977HClWuzpkTJMVjLm9U2cf5KX3fTTpxfps9heQzbauvvOxK72eIH9MccLe_QTA6c2ZfhHCmNg4hH4jauHOqBZSf4LQ67VQ_H7SKoRxsaLaCR1x46yvzmBzBHtZ7q45vOLq7D-RBhPxPp57d4Ivju9N_EW3K61RCkVgixi2TLRAeCnd9_OihE3vFwjFdCA_Aqs5oFjeuq-uTs7OklgAmodX3c9zS6ZW3ZndorVh5icws910XOygVPl8aUUdmc5mmXtmOIDmzDOX2D9zYvFWAtINiBbmxoKIFe_i9EAbrJls6SkXZ62xAljWDiyVSoQLqu8fNUhqrMv6VYqA177WNdjMwPWfFUOyzpmH1UNGtLutPw-ILn6howPhQQM9iKgiLsCLyGzpAKsgYunFK2ET2eVUfOoUz_lSrq7MWlMc9AiHoW_XSG__oQCF_8F_2X6itPeJF75gXCS7jNRWeq5dGINoFmXZ2-gwYmBKhiwADd34HDFlRBYQUPKycoFAc8HMD0mzxONF00U0S4Kub1bz8NAA0Sq6-tRD0uID4CyspEOc0OtkUw0CtoggCwYIxo-SaA02VgC56UiPDz0vU4rpddQ-3QVcnCJEeh81iCV8lJqHt_oIQacWA&sai=AMfl-YRnhQVAinFKiyF1skhy8gVvTvKSAbrg-kfAalwzUkNkwcG7EsP8u8YBOEW7StPzptSIgfzjc4fwSJRSLTW5ZGp-OSQJu3c2McFisnUTWoT6ILqmeHQUsmoO_Y3q0NL5T1-vSy4nwftQ4sxO5Kwnnkzl-i68agUqcBqqNeLwQcWMXvoqmAC4334noi17a5zJYJJXj98WbbHOow2ks6MFb6L8JvQlOHU3mc51odjre3k2FEMSU7eK2Zp-08MV2UqcURWstiiOegZmOWbSOLgOu22QP2sh6b3aO5pUAV0IZ-DLS54eT5-TnpZxw5gz8OkkGYtbZMk_Za31t3OsF26pijjhVFrvongVLtewj3Wz_Ukw7wP44JTJRq4GRGaagIhMMe4tQktltQJ2spiY7ucdMVlJwRYMvgP5Lfa367Tkg-f9I4W7OSDIoSWLAmIZpdG-usvXTOZCwOOuXqiQ22HoniPBIQXpnNq9N45WuS5zX69-Vxk42TWrlnt3fvMIw1vt5kTw5tQeIVOTwihZyKB9apGUIEL5VJCZHSPvMZfOnP3JJNvNOEnZ0jDcICJf2-Uoe7kTrZ_g9E0yjsv8WJy6WmlimnoL6HobCaN5Us38JeYPNqjFxuhoCaND5byJDs-ZNNUypyOB94piAiaVfat7P4wjZT1NoFuB4JemuyYYdtiFdu5XyOqPbTugJVgqSHak-J3O4IDR6b6RHEEn5As20mTSHy6uyVnF1x4QPKDql4NMl7dKCMrOGdVP9_nG1h6-lqKFFQ7c_PnyPuonxdl1TREPj0Ep4QT7Y0LXMXN4K-Vvqg&sig=Cg0ArKJSzFFL8b1LD0yp&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVuJGieYJQK39eS-Y2CUWDoOCIzVRir8avb_pfmt4W6daS0pYed4BT_PikuxMYjuF94Ve9F0nGQ2svXqP-xfdVFt1r8QzeOGHqSU1MziwD5wrtOyg3sWKAL4yN6ca0JYMEKotDkBMah-NyPv-hb1hJwjP8wT9Nh8TA77JiO1uCnRqbBIWnWzhxm8TfzVcg-NgBrGKL8cWWKHOA71iOAlpjK3VqZB5KcU9Kkamjnm7fEIpo034Bmc67DbjWvnKYt8XEOZxp-awYpFFtKWCmKlq2j9-jIEQVbe7SB1XtcgiHaVaYksKm6R30hTdtaUx47yk2n3vrPCDcDypj0BNGaQwR9JhBeiAj0n6Ro8b1-sWttZFwp2RNlYIGGxKC7dJybgNl6s2kzHyh4aFGNHlibR63llkvMn809hHvdIAbHxf91icD9YdiFgCv093aPCsnWnDD90kCbaJAao5OidfGDEs5p-l0RZlNdTTxp3AYvpHHv6aYRzEPRFOr5K5Qs628sAncYxPx5qQUprwEhXdiIeBUhEbHyybNFAwNT32LJazQqLcY3Zw7tmPUth3pH7-TncZ4eHdciAMt6NBaJk_dLFZb3qLCSqb75gIRtGqwQMY47h5bDZ7LpTtcuFQ5xQ8Vx-TKk6CN-uJ_-rD5ASCYAg4ViwOOavIVvslopwNVFk9LBIwVmpXFCu2a03RIlZ4hMIrTc-85u7TPcWA5DfowqPkz-xIqiIRHX4_wzUZyszhlFzHF-DRSropss3JTfA3avQOt6b4_Oy2hKlVgbp9qJSd9w0nCHxfwewJY50aGcUGfFjL10IeKQHpEyyUkk-Rlzdi7PWpnWv8mbfP_aZ8viju90c0Xj6ImIN9PjFugXVMvwonJS7gjEiBhGDTPozSlcJXAtAQOaNLWmcqzmmCiMFPM-us0PQX7YlRsObSILhDktI7WxIJ0VpgOnK5nGcniqnhzw-eWFCKEaNBF8_NqkD-jnFS7gSM635L4pa4Oatqll_tlYcN7nm8V3YIG7S3x2DrMR7NcvB5IcjC1cGhTIGQLkw6WN1BlSm02UIKmY6utwKpm2lCOtU-Vi6LDjvU1Eep9SUJ2lbGbA5FRsjvjTy00u7BEtzO6XJlidm_-jXE9OHzay_X3AxGmqPLYbN5VAqrxBy3SYbuL9hrt_bhc0mOcIfzc4erMFBiRM2-ga7NDoRy5anBPG6lxwnaECyGPTrcWfplXjrHmCe9aQ5eaocAMvoU6FPiqN5RUlT4rsztLZJD_dQRi21SNgHXvslchu9It9mpmqxDk3YkVySIQvSiHve7V00YEtxQpFATW2dB_R7WUNKeOtQY44IB4XT53Pn8dqxMAN0E4gAx7DTeQlT3kqlwnheZWk7beFmNXuJGyA6zhzmUfOmfeOyX1wFJNYvhgsjv-uR-UGrBAo4ntXMnU5l1INAf8HbXmJuygS9eMn1njiUSFUazBJYFozUZBszCzGJBaFNMplzvASnNqth_qRdH97Gsqt56zUqqNjREihkjxRqV5FNHDVe3fF7N-znX_QmIdUEZSEnbKmFBgyRjAKsJYHTT5KwH_pzr0RGHVg2snl7A5vvrXPyLoFBh7SmRzSVcIHLZ2WH_-wOSeO4euYwi1cjvYXDLg7atQixo7CnrhZE8-cHNUYOAgtS-5I6uyNnng3VrfgztXqV2TdziNxfCeGsX7AHccp4vsegyrsv0O6DshoX2bAIPfXwpCPOnaNmG2FBDfdTBE1GKjWjoZG1PA93o-B5HZ_tmfOrVmGuG2zceOdoZUKtdbgv_1WERCuJ99LzfET78KZuXOrcTTpP8i1hKY8pYP6WvsN2-KbLEYbJmeD6e_mWTcGqUeyQUiuqpLVvDVlCfNZa5UhZYHjcBuAFS5GSC0hBjWgRgQ_rzAyrMYram8Hbno50VglCEXH-CYWxZI4sy07YhYLvzojq4odnvOQBN3-763b1X3ILz3t1es8xJq3br6huswwamBDIymnRujy9RbBNSrnrbBDwuklo95lmb17FAex55m4X9Iaf6OJZaHCmCVkOe_jxSrdvUMGJbcdGv5CTegM44WXyTDwD5OOd-XEYG-WpT5NgYH3BoNuxkMq11LVmo8rXrxiIvhQ62Aa75OB2xN-zu10_LZX3Juw97R8HDOMiy3xRFUCrw07id_zRH5S1UPL4sYdSnZOX46Pbfn4WPLimI_oj5imMl1DlyjNbmAe7jomLWI5qJzIZ7MeP6STNkvvf3GOpzEVA_KrDn3ZRruTTP9c_7GvasIURnnjVb0trbwI99TOcTNOxGfNtJNzjxQPQeXzXHh8VQpf2nkMQx3O3H7jxwNaQ1-7OeAJ18aldqTRaZ92c4ABvb3H7q7eS87oy0FomCagLV7NtDyE8A)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkgCwdTLD8iO2Xz829kIVCVNyJELidk9AGbAtwUjr2SWJ_9YNQLelswRVmtWQukJ6p4p_bWaLZPBa3iGBXr2knjkyvOA) **sysfs** () returns information about the file system types currently present in the kernel. The specific form of the **sysfs** () call and the information returned depends on the *option* in effect:

1. Translate the file-system identifier string *fsname* into a file-system type index.
2. Translate the file-system type index *fs_index* into a null-terminated file-system identifier string. This string will be written to the buffer pointed to by *buf* . Make sure that *buf* has enough space to accept the string.
3. Return the total number of file system types currently present in the kernel.

The numbering of the file-system type indexes begins with zero.

## Return Value

On success, **sysfs** () returns the file-system index for option **1** , zero for option **2** , and the number of currently configured file systems for option **3** . On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EFAULT**
: Either *fsname* or *buf* is outside your accessible address space.

**EINVAL**
: *fsname* is not a valid file-system type identifier; *fs_index* is out-of-bounds; *option* is invalid.

## Conforming to

SVr4.

## Notes

This System-V derived system call is obsolete; don't use it. On systems with */proc* , the same information can be obtained via */proc/filesystems* ; use that interface instead.

## Bugs

There is no libc or glibc support. There is no way to guess how large *buf* should be.

## Referenced By

**[statfs](https://linux.die.net/man/2/statfs)** (2)