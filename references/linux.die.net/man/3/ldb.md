---
title: "ldb(3): light-weight database library - Linux man page"
source: "https://linux.die.net/man/3/ldb"
---

# ldb(3) - Linux man page

## Name

ldb - A light-weight database library

## Synopsis

```
#include <ldb.h>
```

## Description

ldb is a light weight embedded database library and API. With a programming interface that is very similar to LDAP, ldb can store its data either in a **tdb** (3) database or in a real LDAP database.

When used with the tdb backend ldb does not require any database daemon. Instead, ldb function calls are processed immediately by the ldb library, which does IO directly on the database, while allowing multiple readers/writers using operating system byte range locks. This leads to an API with very low overheads, often resulting in speeds of more than 10x what can be achieved with a more traditional LDAP architecture.

In a taxonomy of databases ldb would sit half way between key/value pair databases (such as berkley db or tdb) and a full LDAP database. With a structured attribute oriented API like LDAP and good indexing capabilities, ldb can be used for quite sophisticated applications that need a light weight database, without the administrative overhead of a full LDAP installation.

Included with ldb are a number of useful command line tools for manipulating a ldb database. These tools are similar in style to the equivalent ldap command line tools.

In its default mode of operation with a tdb backend, ldb can also be seen as a "schema-less LDAP". By default ldb does not require a schema, which greatly reduces the complexity of getting started with ldb databases. As the complexity of you application grows you can take advantage of some of the optional schema-like attributes that ldb offers, or you can migrate to using the full LDAP api while keeping your exiting ldb code.

If you are new to ldb, then I suggest starting with the manual pages for **[ldbsearch](https://linux.die.net/man/1/ldbsearch)** (1) and **[ldbedit](https://linux.die.net/man/1/ldbedit)** (1), and experimenting with a local database. Then I suggest you look at the **ldb_connect** (3) and **ldb_search** (3) manual pages.

## Tools

• **[ldbsearch](https://linux.die.net/man/1/ldbsearch)** (1) - command line ldb search utility

: • **[ldbedit](https://linux.die.net/man/1/ldbedit)** (1) - edit all or part of a ldb database using your favourite editor
: • **[ldbadd](https://linux.die.net/man/1/ldbadd)** (1) - add records to a ldb database using LDIF formatted input
: • **[ldbdel](https://linux.die.net/man/1/ldbdel)** (1) - delete records from a ldb database
: • **[ldbmodify](https://linux.die.net/man/1/ldbmodify)** (1) - modify records in a ldb database using LDIF formatted input

## Functions

• ****ldb_connect** (3)** - connect to a ldb backend

: • ****ldb_search** (3)** - perform a database search
: • ****ldb_add** (3)** - add a record to the database
: • ****ldb_delete** (3)** - delete a record from the database
: • ****ldb_modify** (3)** - modify a record in the database
: • ****ldb_errstring** (3)** - retrieve extended error information from the last operation
: • ****ldb_ldif_write** (3)** - write a LDIF formatted message
: • ****ldb_ldif_write_file** (3)** - write a LDIF formatted message to a file
: • ****ldb_ldif_read** (3)** - read a LDIF formatted message
: • ****ldb_ldif_read_free** (3)** - free the result of a ldb_ldif_read()
: • ****ldb_ldif_read_file** (3)** - read a LDIF message from a file
: • ****ldb_ldif_read_string** (3)** - read a LDIF message from a string
: • ****ldb_msg_find_element** (3)** - find an element in a ldb_message
: • ****ldb_val_equal_exact** (3)** - compare two ldb_val structures
: • ****ldb_msg_find_val** (3)** - find an element by value
: • ****ldb_msg_add_empty** (3)** - add an empty message element to a ldb_message
: • ****ldb_msg_add** (3)** - add a non-empty message element to a ldb_message
: • ****ldb_msg_element_compare** (3)** - compare two ldb_message_element structures
: • ****ldb_msg_find_int** (3)** - return an integer value from a ldb_message
: • ****ldb_msg_find_uint** (3)** - return an unsigned integer value from a ldb_message
: • ****ldb_msg_find_double** (3)** - return a double value from a ldb_message
: • ****ldb_msg_find_string** (3)** - return a string value from a ldb_message
: • ****ldb_set_alloc** (3)** - set the memory allocation function to be used by ldb
: • ****ldb_set_debug** (3)** - set a debug handler to be used by ldb
: • ****ldb_set_debug_stderr** (3)** - set a debug handler for stderr output

## Author

ldb was written by **Andrew Tridgell** [1] .

If you wish to report a problem or make a suggestion then please see the **[http://ldb.samba.org/](http://ldb.samba.org/)** web site for current contact and maintainer information.

ldb is released under the GNU Lesser General Public License version 2 or later. Please see the file COPYING for license details.

## Notes

1.

Andrew Tridgell
: [http://samba.org/~tridge/](http://samba.org/~tridge/)

## Referenced By

**[ldbrename](https://linux.die.net/man/1/ldbrename)** (1) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CdVw8QRIEau_7KPTa_tMPlr7u6A3q-9uEhwHhx4j1qRWAjqGV5RoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTXAU_Q4rD0TR3NCBvgatfNi80dj22SIkhv2kz_m_yUdDhUKd2dEPimO0ORSi0rVOqmgcn15ZnLvtPHuAiAQwras7o7gg9fXTwsKjZzX8Xs1Y9zELMnApCyCC37M6e3YLbn-xafzyA_VkSa6DjaoUYSSZ43PZlGVl18py64baFsP4uDnaxLy9sFJop7CoeFhTxDaenkBq752-iSV4X1ss48wE7em5XAGlKTpO4LCWBanywRzka2fso5Ca3YyXbGdRbs10CgmhRCiSLfdxfeomQl5YQYetm8dxENwASj1pzZyAWIBZqD3ZNXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYt6XG_Mm1lAOxCVapuMwZBruYgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMI4qbK_Mm1lAMVdK1_BB0Wnxvd8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAMCF60ASCjkyNDY0NDU2NDQYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIr6DK_Mm1lAMVdK1_BB0WnxvdEAEYASAAEgIqq_D_BwE&num=1&cid=CAQS5AEABaugfbwsOnMkY3Do1IM6s42o1eHSj7SPXiCZoTPA_XzO_0z-3cCECn9JeZVvMYFD0ywkvPVlWMTIIwws6PmlUVl7uFtXjAhhFIc83AB8_SP56jTIaS-f2j6vdMDkmFwuJAzDqRzK7NwjQ1jNODScRtbW_34hePZedN1i-xRWJSlcGERH8KJVstCab9ZerQRnfr7dpCuvdd28A1zL4eSvqWIfE_yjNodb5FpgCVO7FBZnL8z6dx6nn4gR2YQj2Mu1XbztD2zYm3ouPNGx9HLSKg2OG9lVLA92nlAdQwztcZUkJJYYAQ&sig=AOD64_3wRfGGTsmKYaxMNb13Ym02CmDy5Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313160995%26utm_campaign%3D23395254682%26utm_content%3D789432421671%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMIr6DK_Mm1lAMVdK1_BB0WnxvdEAEYASAAEgIqq_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXAwQ6xs662qQFL9zECRXUB_rdy1Mz1YLvx6EIZInVB5oB1SD5_jw-YEfNRwe2OWxvXTe-WNVJR5dliUmSHERyVAeeoZWaoFcIoLmxn5j6hxCpURnZ9jRjwETLZetmzU8teQK9M3cNQ4gPoCyqbQF-rzccwNgQFfJTEdTK-uPqdKtLpER7xFt-COSaXJ6zmPhm7MoAiyhXpAIfR8FkB4DXmIEKu0e0r6QninVAfFs1eu4UEp9qeiKiOpog1La3nLFYREpIZyBnsLbjLMvy8qZjN5btYYZl6IsJS3TnCuDVWRwrtYJyBtK_ubrqbUKeA2axM8gPNuZNiTxba4GUtvZlK5FoHcKky2RJiD-22xvCg19Phv_GxCf36_aYsVCPINaKqdqzaOeJZH1rPNfeMJNmB62zBTZBEW_arppJyo1YMkDlXy4lWFZ0J6eOOe4iERrB1spxjwzAU9gryFaU11U5jG_rA2R8qw7CSK7gA22VK77rCm_8JshO5JZ1_qVfFHsTNa7cZ26NpoHwpk6nU6opAstPLkJ-tvyTrNaaufrf9-APVE6LJzEVbpRQC-LZ_SW0WzYyVNtyWcr3FZem9Ek1c4ys8kYenvLMF5nsLyCkAS-EcbAwa-d9ofG5iylYSRP3cEtkvc2ulbQEcn5diABWaIKtw15TT-uNDu-VyPh-aqyzKUqtCCX00CVNJleMJmfNAHSDUA34kg4uvnYPvJGHijhCSdjLWmSP0Gih1OowznBeRMTOSvCsTYwa0iNqA3U0W-Rj8JGJbAkPfzn0MDKs9m9XFhkHRT-X2IpHJxnnnPOi8BXaCRjs7qekKZ-wKs0j5iD9DbmdpwOVGLFxtPXRRnoyXWHEfw7R3eql-G4JehMpI4KFacFIcpi0qhBYFIt68jqrkJ50LKUzvoeIzTC7nBAc8aT2K7PU3G0hfedsmS3m2PIBo2TP25Tk66roIoX5_RQc_TeDbXQDU1K1L9eL9u5Q6D7yDOgVSS2g0OcSo2T647rm2MFPyn13zuAHDOK2tup2ah60EcrNzQtyxfFKFsN9bQGJh4g-nK6eqsxqLx9gzprn2qkU7dioTQhr8TZzdgXLfgRJ6n8y-frRCOPfjQCvXK6nK3-Tm_-oxQ-7rpxpEuFxKdVyLhAqjAVgHLFVe5tO6QoY4k30C7ZiNntYqAy0Pb8jVDeoMDPJe9gIPiLT1q3IY-jyq75Rz11L911_9bPwWKfeIF6y08mgQgyYIe7Gdcypow0KsGoFAz_N9OrvdUd18Su0jT71b09x2Teh13WKbgdrv2V4FurxA0e1CkgnFGtIyi1Eq-IbwvzNyO6338m7Me6awFwyl8xYm6a0KvSC9ZY-obByJTXIJvFR5UXL9I0ai2lMXvm3N5A79HjV55LjR2Byt6C2xdi6Vh5Lq23GRT7VB3jsdzUSXRpm3z9jKjYDYg_EsXz1LKAMaypp68susUCaKRpSYfiS_tgKSTyS7gPD2SnH5SnP4jIgAhVgsZnz7kxyd5Kk7oHYUeNB_VtuwRFr5BGOKtQgIlVvVbis2xm_qT-jHDG2SgZ79wlS0dfr-cok1B7maynEM6qP8L2JSpJjhuVmuwDP7NkIRBzVqGsLF5wZdQK-379SO-zuFYjaNOeSPRponuNeHOK9UN2ouQTnteZBcgcp1IoX0I_-fUbPXNYUNfsTINNXB6C7Jqd28WgpW9FzAtHWXEX_nsp7SeFMxElcmOxnLcVfNFKB3lqaANqf2zOxik5xf-NK7t8a1rsifLHdEZKMxh0faxe94WHUuXN6HgB5qXrMe0B1lpVg4eDLDwDiA4daT3KVW8Lg40PP2-TgXKN-we-rXlRS44BAD3jNtyqpRv5rjBjhPPO804doJuzRMltyATm5JelWNHN6rNWQcEfhp46SYf6yDWd8m7foeuIEpInxFNBPTa_uiKaGMg7Mh5MBT4GGocDjCLtSQ79lnnkaN4EybBasWJDXGFaobS3uwZ_CMqkyciUPX7KDx8E9T0_m13Qd5sFNwSeTKSMs7-1pu-wDfaayZwezh4Z9b8KBENH56ZZryXdszz8d-TX_ybBiZQvL_VDh_NBqzHNpgn9f_WV06AMsrIhxyeI3aCdI6gQgCg2GVT3zJPF7KvFlsoRtpOuCMIWFdmEY9t-KgA05RgMsUyvF0xehdsfmCDvLDhFLSxgK3FGrnPA33O3iaHHmheUujLhAMXd_ywE05fvR_SgB1ml07LfEvYYoaLRqsbE0c-AU08iMAvXI-DMHA9A65iVmprjNfoQ_KSdcU8D2hghNvPuP5KnpLIdbzshX33WsshuvjmH4PJWerL6u6ABuSIZZrWLCMbjyBBavmg_4Hvwk1D0y6_z0gm3CszwdX7Q0JQzDJbJK7KTX64rGzs_rp3o_IwnOS0ZGifhmOtQAmczzZ4MSvCm7leM901frr0Yd5h3QU8pwFh7Q2f6B2BoFRtkNehRQd-WjJM0ukiJ3JsBpTXfUK_Pp1upuReOitulEeFCe8bY_aMiuQI7ZSTTZ3RY-ElSm_JhKx2Diej1A8gVEKXfIVO2QjxqF7airZiwDbix2UOSohr9gYWn_eePAA3A4eu8sbIi0It3TKhi6LLGgScFeBV00Bk1de4lFs710w52B_neN1RoDu5grABsWinklmVFocq7mvHuBaWtoL-OUG_LtUztJrlggHzAjvU_BSuOm-JnQxhSfmvIL6rXNoFBrCdt3CJY40UtdHGmcRjIRmsw&opi=122715837)