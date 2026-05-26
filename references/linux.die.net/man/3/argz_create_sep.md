---
title: argz_create_sep(3) - Linux man page
source: "https://linux.die.net/man/3/argz_create_sep"
---

# argz_create_sep(3) - Linux man page

## Name

argz_add, argz_add_sep, argz_append, argz_count, argz_create, argz_create_sep, argz_delete, argz_extract, argz_insert, argz_next, argz_replace, argz_stringify - functions to handle an argz list

## Synopsis

```
#include <argz.h>

error_t argz_add(char **  argz  , size_t *  argz_len  , const char *  str  );

error_t argz_add_sep(char **  argz  , size_t *  argz_len  ,
             const char *  str  , int   delim  );

error_t argz_append(char **  argz  , size_t *  argz_len  ,
             const char *  buf  , size_t   buf_len  );

size_t argz_count(const char *  argz  , size_t   argz_len  );

error_t argz_create(char * const   argv  [], char **  argz  ,
             size_t *  argz_len  );

error_t argz_create_sep(const char *  str  , int   sep  , char **  argz  ,
             size_t *  argz_len  );

error_t argz_delete(char **  argz  , size_t *  argz_len  , char *  entry  );

void argz_extract(char *  argz  , size_t   argz_len  , char  **  argv  );

error_t argz_insert(char **  argz  , size_t *  argz_len  , char *  before  ,
             const char *  entry  );

char *argz_next(char *  argz  , size_t   argz_len  , const char *  entry  );

error_t argz_replace(char **  argz  , size_t *  argz_len  , const char *  str  ,
             const char *  with  , unsigned int *  replace_count  );

void argz_stringify(char *  argz  , size_t   len  , int   sep  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DrQJubWDVwOW4XgQHRPMnClWLZ0DP9QvifuMvIuR4PD08cOWj0wnA6aNcY5yvseq0RiB8hzNql5qlM3r_Y9RRwfGtwfV5GfevPuuAeEIniMXtE3yc)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvn5_Reh0imkTQpicCqwfh9x--f5OAW8Y40l8hQpb0Y1ptvYmFNDF_OWM-OtKuwc11tXuyi58TMgs6teYb023oXacT_tMwHtB1ocQoRNzagk53vFqrmEIYJ6LdP61u8bKQTX_7GO6EtN9tPmv6Y-W8SHtvkj-O_UevCfx04848eKnF7Qp57jWEpi9KEPK9oh1b3R-veNuglhBpwcCQ_o9d9c7ZJP27E3dTxtq1PZUYgfAuAzRj_ev3wgTGzbDkicXhhnb_9m9Hz-Z6hJaHXyLxqUa4sxVVzGwnB7WPlwgmtM_SRMeqjWQuM7B_2n5XyfvjdGUOib4hjYKcBwNpkg4P-uKXWE2IyYnA-h8RzRNxOQJOBA_QOr_QQQELw5zD0IxjBp7bsajN_oHrzTROmQ0N6sh-JQ1HUaty1PU-jpSZi5INTYqV6LlbQSdVGWQ5lozLDtH00MWmeJAYW6XkxB5YoZ-5pELcPPC7_mfCqBByYvZScjWW6i2ErKfbkJmxMo7Duy7IJhxl_RFHB5IJNTXMbyXun2K2OZfgiLgVJ0mDhZZgoHnR4C5N-C0XNQ5xjfUWerfSb5zCgiG_LWNdrgCX5rfUQYlvnbi0W7UMobhshRgPNViH-lhMPm4YnhOQw5bHBPiFtAePDU0NoATqMw8zu5wvCgTwCNoE_br496iZPonaG9bBhSqm7RaGYw-Zjn94RqujD7IyD1IU9gTKWi-SFSxvHDPc1xrbsbpX_NOiZLmz2xHZ4wWdSAe6EgBeQXIADa8E_gKpp2papUiiWJNs9hhA_xwA79PLOMgNJosP_4DgCw2xWhiN8BJbfTiXU0KPCLEW9ptLI_VcruxpReZwlJ5J-t0qc-UI8Tr06UZ4FifLn6qzwR0SYHQUa9yjLh2_FXR4oEY-sKVKcnEy5ilxDCAaMu6X-h6pa43Vr1hl1u2hW4n5h2oDqQZ8Qik0pvCb2ex3fuj_QcDGHo49_Ke3WVj7H8zp0fIAhO-WuGBovC_zgU5s0917-PcFPmhaWj_S3obuZ2k8QAHk-vkcTxirR24_AgAd_ouDvXCWbyrnWahK8lraJQHjiAKRTJWDHupaKsTsjKg0WCPViOGPxhUkWtS34_N33S_LGXyDM8jZtNk8SBWM8qgZZU-PVFJKW9qfX689ZC7AByeRAMEagZ4c30DJ4LNSrRHE1AOPRln83i0IzzS5TRf6YtDkFW9O3dlobkCb17w4Auj6vg63rZrO0MqJ2e8FCliY9aqOfU_TpM72i0GFMbOnrjOIQPmrlsXrOoRH8XDh-4ymu2z95D1i9sveiYaZ7FkWHYQmouD-6_in26PGG50wg0Zkm9cpiP6nJfTerLNXWJ0Di6lXR30iEGH61_ChSuIshxaefhlH59G6xSpI9sHbVylKCKeHw3yL4n4IJJKwbMZL5FQJqbNYGTn7sNQKV8Wz6CPCX5E8WcqayS091rrSGbzQ9-gT9HBLoSoWBetFrZX5zjLnjEEAW6Uwu8ic9_LxwftwHXQ0mdCFIi35kXIKnteEA-GIcLnIOgyUS4OHJaZYcQFq9svSw6cdilHHf8CeVOpyaxNapLQAbryl8Se1ghlJwpcnUJITaKN5CLERLozkJIOkML7tRlg9XssGdI2WcS-vRWZBPQ1g5Ts9Z5k-vd6NMd5kZuxz5PSlw4RGyN3vQKYGXo4v-uXdL1CyHuAkh8cITJacOnv6OsMdmNucze3PRUMg&sai=AMfl-YSzF4Vftl-7xQL5pFzVSnvkdC75rPTxEyveotqOmCic_zPD5rG_noFrQJl6mjwIIs3wsjzxlLf_7MQ4drUoSs2WnEwdg1c5gaRcy89aY_utF4qkO_U8Xqc4TYrLCQoHE4OgXDdTxbRVn9m-aSNqM5BK7fia49ojjkl2O_8vWqSP5ROlWBkbLYv1GQhvji8BUeO1WO3Z4DALbPZaidC1PqGR0ccoCjwvqfwC3WQnz1rfawYcIoDgaLe2b4mlZX_D7YWmcN1EVftSqF8LSQyZO1wIMDs_7aWx_Tb1pScXg4g_HGQOaFoJy6wHHMhuTIS3VmRqOefMU7qIaD7ATxnZJVIuGP4hS8gX7SdGxPzVXxdttRq4DfFUklo_A7ZvKw4P8AevOC3bIPAd2gZIhsZQEddwVp0owYw_h00HMdCw5VGnRyOFmqwZaTyxr1xGo96XfPzzYgvLuLv7QZ_-uXyMp6B9gJWLTrrGNltm1AXDH_bKxZX2KoAv_kROirhZrYu4EMelL4QzHr4kvGI4y6JcRYYpCyh8wGJBMReCVlEPHW_69i5YYvRTUfo2KZ49R61S-vajuku2i8VpLsiTUgsABC9fTKG2Svc-8DHIB6KUxtpxgMZ_kKhYHNVA6hvMsWA4_kT9mhq6UV6DNwHZlr1MZPlBiV8_7nR3fnjt_7YvpcySMFZgUopw_Mf7nXQeJdE3pqjAKp8Dxs0CKhFQa1LVwnFKNuIlQRAI6NKwgY4YbB7mpfCzrjGVok_-gL4LCGFQwpY&sig=Cg0ArKJSzH_Y59heymKn&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWOfOsFnYaYaAh_zCp5QKqmmZRWapkwf9sHqRDiWcI0bV6RNG1e-idvze7e6jo7yJrcbp1wNYg8LDlLVxVvR6mWtIJYKaD7K5G_uD_LMowG7IqLWWyu4lM0GvnPbqYQINGlpvqAxagpTm4JW-MTHp-Bdvy5kV9EdzM-oyT5DADRe__PaGIMa7hyerxCbl-7RmW0a4jxIcTWy6B0O0DZAuYhzlOO6NHtExAmYJG1XjBvzg3Vbjyuotp2MVwsiJ_GTu2VQh-d6CKrBvcOB8zpwnIy5psS74FyqfYMphZPRTNkV1nx2ssOA34rs9VB2-FuLA6QWN_kr2ev1qplY7mmczvMTwbVzuibs7DswpxOHDkRP1w_hL1LvWmEe3rUX6u3zBpdpTfi7-mzZ68mccIL3MhLtgZB-2hdyAW42sqiu94qaaXpsPy_UcKD0pvF8Wh_ezCZjq1d2CwINbNWLIUFMLez3kVMSJiT_rVpe_v6ABD13QGGZCWeWsfVMv_LHfq3T_o2JgL6U4Pj6MsGJYeIoQN9xz05SuzgoArmXojVLJsby4LtPZaQfslt9x7JzMUzVmlOy363SD5iIzrSiYfIkCa3w_1EOPdkcUbJqSM_6vry45drSjSI3Gfbaaa83eiIwSG33ZmPGJeFlv9hre5UK04uZBj5nF6h1TesTi7b3d-nmfpirjgTzM2FQr2h4-KrEkfp-DqHPdqhekp1IIWtYhuKH18VP2naRz-ADvf3WB8jGMoMQjQZ_z19-Lzb2KPy5AhUuTRBYjbIA19MbWphJk_QVjx2_ZQa-ICyM5gGB9krvjnnN7Z31A3mZr4GfFSbO_KY7VAppkTD9W3waAgMhCwPf2hwCE7bnFCaDwpO9n8ht4tyThwDRfkPPmYXEyn01b-e8FGarlVx_JPhVKcMFyoAoREH-ACN1cXl_fJxhz6Mal7vJL0dsz3R-D5RV21aO0SorVoBr-YAIl2kNL4LJnDXV47nlm5Su5hMwP-f_nhPqdCIzF49BjMe0k-w-Jvp1Mht9E_WlGZ7K04Y0Z4kY3V8cgVtTcYjQoTT55VHInNCY1GIPp_uzrJ-as1576Q0dH1Fec7K50OXxfqWLTkQDgpE4igIQM7uBEaxa4ItzupW9QaQyS4-rsnGNA5Q4JGtyOI7WMyJitSyEMfg4y1DUZsqph0fZxFya0wHSaP_TzWl92iiM8BM8U213oIKp-rLsNN0EezzaolxBUvukW0Ukf8wVuK5n-gEanEiQlVWL9wjVs3HQHH_9CC4uyEpK5zRRZpPfc8JUudIOsHUwwcZrFTebd4JCjsMb-1hKZXplokFILRZTRHHKU6RTn0C0reG7vRS9H9fr32R6iBKB9afECQpghLmR7xRQIqZVZC85nIGHEqq0VINQEgzLRLP1yWrnlb9kbOZBAPYve0n6IduxmzwFfoSKpo-Wt7XdM0kR-1n8iTdLNGkh1GY8F2gO1IzgYu4z_aH3BpxI9-_7QNzh26wwoHqLrcpA5uZlES-cuuLQwRxbAMU1cmuOEUwJYIXXWU1aAsMAjh4X6RU-ansjAMUxO4aMf5KKRGgc5_41NL8818rRJSJZyviX9YCI_ChTqs4Kw8Sa65epADq7vkZbnXZQvY2EniIReQsGUOwf_RK9yJ3VM4XLkl0t9NiMgkTERn_7BioHKVyow6NUrd3AkICmd3xC-yAAeUhrrICeXlHZJ6lRdCWK5b03EoLQaxiC9LUVbmvDZKVx0EqPFzbduUSUSwhptuXxw73eammtyp0KzWNRSUQ_VBq3HMn1kRuwoDAVXz8SL50FeX7HLmncRJ-IPSBGlnm9o-MR9vEkX6jIlR_LzYxbB8sux_0O5yB78TA14ZGsiMFVcg3U9QyY54p7i-e4YYsFK24aKbzpkSjTYck2tJp8gKq-dA4wdFcakFK4iGG15-QvOabq0EmF2D1AEPg2xO2A8TPBPg38JQ3eFj6QoQVCNhvX2VwVWsOLtNtMeVeZElMf4R3F3VZOMggKwu5LWxc6-rELZude5nnaN91v3KSgc8ywbYEBX1pqGKA3_A52oIG2cOhiPSoOB4DYl1nkBYhfN0ZXHAsd-_aXSuaQVPVs_HUfrQsSKbhE6VzAQc4oRpWLdISIcGOr6hk6OAuegXXNrk0Rsuota2pO213RUKZeh7delFEqjlM6V8M0yuam0e30wP-Kz9givOAeoVgHYKAY86uy7hbdrU9RGCE2WWyoBx15Xb6K3eVCDUrL_JAT1dd4T2OU9hNHidr0vSHMUfToD3-Ok-eNzwNLO7tTGTvrYGQ3UHxqsPntMqJvCEXspCKVpwXso2bC-P9KaVEB0DQw8R6X4HbNVE6JVe9Pooj2Hp6DouSascYoe4iecRtKeJepg40T53RQqR_BXw)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRECeKkYBhg8mbWRCmxBVTjHrZbi3cdnAgeSWlxk0L1JNbehOhj3iNdlk_MovbQgblFiCg-NVnbGBAnNrgxbwf2sWIJDg)

These functions are glibc-specific.

An argz vector is a pointer to a character buffer together with a length. The intended interpretation of the character buffer is an array of strings, where the strings are separated by null bytes ('\0'). If the length is nonzero, the last byte of the buffer must be a null byte.

These functions are for handling argz vectors. The pair (NULL,0) is an argz vector, and, conversely, argz vectors of length 0 must have NULL pointer. Allocation of nonempty argz vectors is done using **[malloc](https://linux.die.net/man/3/malloc)** (3), so that **[free](https://linux.die.net/man/3/free)** (3) can be used to dispose of them again.

**argz_add** () adds the string *str* at the end of the array **argz* , and updates **argz* and **argz_len* .

**argz_add_sep** () is similar, but splits the string *str* into substrings separated by the delimiter *delim* . For example, one might use this on a UNIX search path with delimiter ':'.

**argz_append** () appends the argz vector ( *buf* , *buf_len* ) after ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . (Thus, **argz_len* will be increased by *buf_len* .)

**argz_count** () counts the number of strings, that is, the number of null bytes ('\0'), in ( *argz* , *argz_len* ).

**argz_create** () converts a UNIX-style argument vector *argv* , terminated by *(char *) 0* , into an argz vector ( **argz* , **argz_len* ).

**argz_create_sep** () converts the null-terminated string *str* into an argz vector ( **argz* , **argz_len* ) by breaking it up at every occurrence of the separator *sep* .

**argz_delete** () removes the substring pointed to by *entry* from the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* .

**argz_extract** () is the opposite of **argz_create** (). It takes the argz vector ( *argz* , *argz_len* ) and fills the array starting at *argv* with pointers to the substrings, and a final NULL, making a UNIX-style argv vector. The array *argv* must have room for *argz_count* ( *argz* , *argz_len* ) + 1 pointers.

**argz_insert** () is the opposite of **argz_delete** (). It inserts the argument *entry* at position *before* into the argz vector ( **argz* , **argz_len* ) and updates **argz* and **argz_len* . If *before* is NULL, then *entry* will inserted at the end.

**argz_next** () is a function to step trough the argz vector. If *entry* is NULL, the first entry is returned. Otherwise, the entry following is returned. It returns NULL if there is no following entry.

**argz_replace** () replaces each occurrence of *str* with *with* , reallocating argz as necessary. If *replace_count* is non-NULL, **replace_count* will be incremented by the number of replacements.

**argz_stringify** () is the opposite of **argz_create_sep** (). It transforms the argz vector into a normal string by replacing all null bytes ('\0') except the last by *sep* .

## Return Value

All argz functions that do memory allocation have a return type of *error_t* , and return 0 for success, and **ENOMEM** if an allocation error occurs.

## Conforming To

These functions are a GNU extension. Handle with care.

## Bugs

Argz vectors without a terminating null byte may lead to Segmentation Faults.

## See Also

**[envz_add](https://linux.die.net/man/3/envz_add)** (3)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW_y-gkmskjXzcxpX4vwPSB4YmDrMnvpuoYJll0ZhHw42QSIAJbYMOWdgYdENoM8ksvonBI4Z6_UNTlJkxKZu_kyVbYqyPh5S2jSN9JjFe3FIrxn2IvRPLEeG_TCbqvnr_RFtheYDqACz1QK6JAxVuPrzM-8SwSoP3sfQBdftRDL0ndWsjNHsnDtVY9vphCxooPPpoAr67o1CXyfpoIRXMhGVO5OlrpJSucbG8Wj37tjjI4bgF9yq8OA9VketCfxwNhxPCNQsyyOIzoElYQuDIwN85qMSdGC7pSj_Z-GTlAYQmmpjly8fjLgMQwvzsmN192TtWPX8RdqYV3HFklw26q018AFh0PEtQZe53Vf9Kkq636Xz4NOdoFAENVO4oXomS8-007tkcEGDBiTVRlgi55925ZtoOJhJ-PuiEOIjoMfuvJTo6xxKXpUXh_TiYFYqGR7dndB-xa5dDgQG-i7DYNHmjKH7izjPzt456gtiU1-aie_v38_2UBK6L2O1V__Vi3kuSjxvfEUzTlJBxrff56djtmCmPnA7dR5UWeI0fOfiV78JXSwL0MmN75UguBeBgcQYUiRiWyRNbSaRdid3PYxhBZ-aVZnPuNi2FTdaqh9k6mDQcY2koRhH-w9jwjKy6vv4o2cHiQTbX5gcebqeqcxYciYFNpUcKaE3pQQPBkAvRD16Vr1-VpKuxxjysXNXJK_g05bnuryR7LEH02kn8sQ1Nx1Ldh07Ro5wu-D6pIDk2vhbj4X6GFfVvmCrRNcp4rL62kZcV8Q6t2qAeUyHuPgBbWFQJ4ihu4wb0K78CUYFD7xpnfUrnldU2Gwjf0PHABaQxwWPt8hMv9VV39qln6YSlOPxoHdVurd8OE6-TB3kiTqEsKn29wTOlJKOxAlf26dELTiPfFzPpuJOEohBLv0D2HobgOV2ZRKEEM_e9-vGDkE1uqsarvRbQSgpzxc2HLMnixS_7DgpkjDXZfLv6TqnKC5Qs71n5S3-kuIpuIKBT-S0MbtHuRjAku3d2I1zYFrHMuy1OD0sjVI32silLnXMtkgitR8U-wtJg8uc7bhRj3yr0p_siLIeEhWTatATiUSXSlqI1zJauLfc8rBh8DsUuaehrxU3riHFm8c8n2D_I1aYMwqOfCf__hcyQeTyLUyEirwn8ttRCizyYdqiAg5-A6Ux50GOvgRjsifv7j0o-gWiUB6YOS_ldLLysyVH4a23kIpjTA5AuEAmzpN-3kcuRzVmOx6fziyoy0g0--eN1v_8rHEaCaFhz5ZbFDWy_DrirXtjaKWRajk1v7LRSV6-QMiruj5O5kFHBHWGd60ZatVEXEcQHzHtTX26RHvhEWkDRXnsHVkoqpw16Ux6CZhZXspGkvn7sdeN2DeMrMABx9iR67cKbfS9O_IrBSvmUvPyx2vHgUaRcawAlhKKJTgv5BXWlOAhy2j9LMyD7E-913QOK2wHpuLNRp6wIc27vKLVNP6g02-4sQOy-9o_Ek_7W_NF5_LmcbFUVRgNDcpS4QB6uHPV2wvuc15O770g5INkQQpGEFTx2Q_vGOgsNblwDuljZbj8zY_ZuTiWbcloUpMrsiBDrQsfk7dJkbgX0qz09SDWCy5jhDZin8Ksq1GCFW1UE68bUJOfuPftA9MjtQiTVBXrAdPl6F_yrpduJq0x5Nf9DgOXKrsAG-aBUq_OQB-x-6QnPVMEF8yj42SehhCvVlmaddgaPO1J38vE8BDIWYSN0xfhYAeHGZOjGR_bhTPHI1hOr1Tkl4bW1F5wmaDrrTw2O_OW4gGq8xR_IKToxFK8OoZUJfHN-eAEwUVpmt96xfY_eBwiqVbCWc3169F8DsD4RLR7m1o_RHxm2EoZzbjwEqBl7t8o19A2JaFFyOFr5ziydIaF8VJWU107wSu_okXrTK8dbGhbMhUkKJBkvAK-LMnoVXQyceV5IaYF-WdUf4KdB7-2p8J6zWWlYiHU5Eoci2xcibHk3L_KdFO0M_0tVOMCR7vOg3JJgwCnIGJBO7DSd82ME2FLF3SgKf8r8ESzwSgYsdqLZQenJwEx9OOkpXWxaygpa2UKi7xgBuWMCD9Ji1uNc8nLgLNtbUMXtRe92S8AXpI6BEvVu5JaKEd08ZRsg4PLXbwHuEppRN0V-dByNT3CVZ30S2TKPdGHZzIyHztSMgsoKJcI7WJnj65Et5PGy4Q06fo-8D9Q7tBX-lbB7XhE5OzOkDe84izZoncrDzED_tnZoeoMXcnu90ExG-PXxRIHWsv5EhFOqxchQkb74fgMk9m8HYr--l7Ggrdc2Q-BJf9coQD_vxZTPlAsTSDUio01oxxHP3ibcJcUPkZaroXxVjcVo6Snhd--4b8HHWIlLDjCySyNrWjDhXLAywJXLD2M0V0PlWKwA-4Qq09yL98egQg4xm7i4temJO2WHbV0v800i9rFpO212VX_OY6ZI6UbIrEKGraPi1pY_xf-oeDr-7I4WYp6aCez0L8W-FafloNkE2VEZ5YhirMHRxWh8BleM5kC3f0JnU&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSVLTA3KRVTyrVrnX3WqwsebxEnBvWSxqFcwR2Yc4-HmvBwPxaRJwWOPYSZSc3wt9PZjqDNeBwfUWGJLabV1BsDQpVrlw)