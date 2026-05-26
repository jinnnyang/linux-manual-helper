---
title: form_field_validation(3) - Linux man page
source: "https://linux.die.net/man/3/form_field_validation"
---

# form_field_validation(3) - Linux man page

## Name

**form_field_validation** - data type validation for fields

## Synopsis

**#include <form.h>**  
int set_field_type(FIELD *field, FIELDTYPE *type, ...);  
FIELDTYPE *field_type(const FIELD *field);  
void *field_arg(const FIELD *field);

FIELDTYPE *TYPE_ALNUM;  
FIELDTYPE *TYPE_ALPHA;  
FIELDTYPE *TYPE_ENUM;  
FIELDTYPE *TYPE_INTEGER;  
FIELDTYPE *TYPE_NUMERIC;  
FIELDTYPE *TYPE_REGEXP;  
FIELDTYPE *TYPE_IPV4;

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BFCdkq6kVqQ140zzR4u29BquwRrD0DE2R-roySKhXrcLEGSrqmbljpj7KqhxKH5QjfEPWsO2Hx5oHarGhZi1iZxTDyP8cuMVuB5zU1hl4u81GWy50)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvT9pQYoqL5hCvSb96x--sdjg5FJ-OiruiETB5Mjls9T8zG7hQqoj8nP_JeFOY3LXNMLLVrCaRJ93HUG20Tbea0SyIzICrMmpSbq-txF47SDNZloKTLWciePJhZdswX02Cg_pTHbo_oBHDVA5kxCvjoN-kXUAxXVmgMc7kFh9OuNDE0QgXyhDWxOhdGNXyddveTWWfyxNaQmfif579Q06M2p6KZroPXv18uevpiuFIAqDANs21NrHCpmCW4U0wGdzdccSWjloGweFr8PwhKnYZig12x24SBgUEX0gbWVZ9jl-EkrA9bIqeK_gx8ckKqTMyCjVGTjGvXyzmfYdk177ZbRKUTybYSDw_WN0sEq1YSJ7RZ0XySYrO-ErCo3rLvc2WTDg36iTPG62L15t0v-O8Q4GWgGJMUaS4XYKSx2svDoeGOdRYlBSSRKa5H-GWTOxPVWEVlmzv8gpyO1dMhzez4eu5lwQngt4ORg8Ug0G8GgJIVZW_fsL3mzs1DmutAD19KqGsFXsVAXzI-DGo6KNv5dA3sEj38p7uYBpalmxxao7JuMB9evY-kg6NmccNGM020Iw-gY5bNEfMFpZdWBEODkuran-vjLiQF9Sp0-gXBJfJJ9-jyRkVPXyrVpEHL9uraLJCRV8hjr606yReJZQcjtxkCIvt4HexwLfi-uxMMm2DOY63aTJO3XSnVtgHsDwKR_MmJgrGkOQRKdCM29IbZiUiRCQkgTRtApSUytQSrDxl8BGd3dDPSN1bMNQuAFxlInWxBYFsJpYrAiSQAoUs_dt4fycT-S_aEpTz9d0F74bQPyqs3W0w5_YbzLqgCMhpwYJJYPP-7spgS0eJmsaPevHhgJ9PigNLiG4BFbSZrsCuNHT8iiFOkfJMss_fnYHIrbwYx6j4eddiGmGpNhT7H_sjOPW5MiueHwBJ67ABSwvix7lgH6_d95KZgXUGfzTz4h7_WgWFwEdOaUsehsiy6H2D7LMh5fbsmh-fov9hcprc7_B3VQKLLCvE5-ZAfAHMdqrFBl9PDx_L8taMHhqS6Iav65y47dB4GdquCRPGkLpvgnZqYE-KJmvhYCuNO-oLb3ZlkWcu7daon-bQCwEjcuzWbMyn55MK483jUwXw_M5-daY0mYoMvK8qjR69spmql-UtzaNQELemqvfBoV1RmlOpqe3VV_nLC_aHTkOA-FTpYOvfDseMfkETwK34Pew4AymZMB32ziFX6o1Kz3RXH0jB_suuy9NHqGDQaGf_H1MUUBHka_jG3He5MTBMx8AlJbTxClMQISRYYXh4YOMVb6IXWYduGWbhabB9Ihq6wp_6Ukc7_tAmhR8-nRDUoW07zqyXiR9LNZ4c0V_fOKDOWg5HyD_vB1Yvw_EkGeI0Q2bm_ZNwEIW58UGqfOyzxDcqtYCKJm7GkK_n9HncD1OWlp1-caXVf_00qTzUvMrtS-hgyy_tAf5AvXeDpCsUcOKMh2St-vTR-Lx-CNLo5-viFdnGc2lQWYmUgnBFu2nlZ1akKaJR7vJwoFMFPY23lKsOnhbMWGTB2CLGRZlq5EjZRViqiDCvngDNLpQv3OY77V-dQh-c5tKCqJpVPqkP0aUy21ffIIVAqInVtEdBG7Nz0ySsSgWh9vtiBCZBke8yeQ8uCimdJbZ8sgvDDEnfgmX0r_iDTO1dwuqmNZjdqbvVmBAHdESczHov4fXHsR0DpvwC8_9UjVQ&sai=AMfl-YTM6yQiyveKWpLiNf-M6qo8DTR3N84svkTWJZQLHRTMiP870N_n7QJjPtOjPhoJRvOu7aFTFwpbXA0f3LeVIJC3zEtznO2aLpBD-PnlyG7gK95oOjDY50KoyP-RrU_nz4iaCKvMzXVII95zcA9cxRBmfPjmCMjjMMZdqWGF9qfIp5VMTVgRvF_u-Eo1gbVJZr4DtbNrz3wN_iSwy_UhNRil3D4KBxYJZqeDFWTDRI7sGeqCLLwOIcN7MyOYR1YaWgcpSqS9p6rAnz1IuWdA9i0F-2xQieO9bhRsGHM50ntrnZjBklnRWgQtND9q8JNxOPUEMmtTOiVfAgdgNugWjaf_LXCmVDnqtapBIHY2yZMaUmetDD-tr3NX8TVY58geHrwX_sCrz4XLNLliPj4NGUaBH4SJ5supjtYcJ4OsWjW1_o3-Ovmrb0SwOl_81ZttbvVaLrRDogk4C45ODt_rfjDY-zccePs9FKvG35AgF-PyVj0XSFP_9wHsppjr0VKvfaS8nhJb-Osd-5xizkj0IeunCkdsgUCaf-xxUjIfpA_wAwImfjcWHG6DlB4bmG37TW-REjQmYOa18Bhp9UQ0GuUKQ7lQNApdiF-JwF5SoP0TvnDU14m-o2VnekU9Y9Hag_Ddepw6iUl1vC4mxmwrVs2zro2UNt0KlqSfE4aTNfhCvYR826A9f3XZPjYme4eba-24WdKQdZyGWYYNba9jCQzpfohRN8DXJJap6vZfeojTRfTGGWScg-v5aCcbb9Y4ybxoLsCF3MZhleXvVtsUP1LW3CW9FL8dh-1m1LfYBFsq3P66y0GaBA1VdLNJVaYwyymcDo9YomZHHhZb2HxdQU1IcDBugfckUEP-u4HB&sig=Cg0ArKJSzE6wvybyM8gw&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUCRM7f-cy7Pv9nzfnZBKhHeHdpjbLR5S-R4zTCjt_wOwUulu2L_dC4IXVFtatz6DyWxpMaEpsgUGM9Dt2sVjhABF2EUQ01xPbnZi5h_C848NSnuRmolx4g9fseAMEgUMUMn6RCh9cUxLOQih96rzQMbcfRNlGGFYUU3GDHfTTvVK1nCFuXWgW6bM5sL70jSzh0eEcDDU7bw2joYli1h43w-ijUyxNMfn6SWDUwij_ap-N7tbb7PrwH-loP4UCJr1o9_agfOXK5t8gK0r8R0mT75xJHZEwrNTfs5TkM0vuDYF7XUYXAROpu0szmeoEDi_7EC-_rXdPyNDUqRScFPzkCsLv6xAVr6z3HvO7f77Mip1WOzhOS0bwiNzQaiyDEP5ei-YJuUwKgVQU0jXJKOSAUC_IJGr2aWW-2fRoQOLfoNSgqNoPOtnE3BCyv1iDPtth7fhXljr_v3QhxqhDlFFLiunIHw_Gw2y9D-MzVaXgmMV_0F5ZpDP5Li3dJlVNkhoLW4yPD9CbQQN-ftClaTghWnecpXyyGnbXHJQf_zmnQnaMJgbdKMaJy-xvN1g_-X4ptZCXpEO0XHZKK1zHPYcenc98PB0qi6dAh8nmrS8F0NQTlKnnVwgGt5vB6BRbC7azUksgck-szfQZ7Vc5ipYK0nbm9Z3SwIu5Ye_zLJEHZEh2fmCERIsIw61sYqTeE3lU-xEUn3ejplOBJXTn4XvCjDAFY3mOL7DcF0MqT7YXEfWnSeKUZo3eVbPcBrRWstqNI8K6t_9fwZ37qJ5S8EzzIBC7gLWmC4POKB381nUgrW1GtiMS121cdbG-Nsn0fZ3SZ6giXMiKWuEBbAholC2dx7qLkF2NrIlUnDDdDqwJkoldG9M70W8bktGUxjVDrnJIQzumyp958-7v8jhkVyHbQX0oyGquHkLVHX2V_XYkLzL58v6XbTRHXDu5CXg7q--nLDr3fmqBW1kt5qFezmi68Cj-6YJEZ-c5dU-b8i_seK6bVXBLT8Q1XrCIdEAv2D6zCK4rjGGNtsf2D56GkcKLvbP5sMAAaUeaInuC4gvVOTxsLKJzzPLFzNnySzAzJAIT9DhOC02pfItmBEbYO7CQa1Mhn71pv05S6W0RfDAOomSKvXoO0k52CGdJzjcpKIopy1Ff59HxvrmLOlYkT5IrVbdGZt1JGYvXySCQ-31iqZwxROVWdKbgU13_drBiTdVOUzWp0ivyfW04elkdCpQV7NetSgZZokkF83jMINM4RCgRgjnzTSp0I8tALfXFd19hx2ZZsq3VEghKxDNILaGxgiMl6CnRk8YSsntdY5KT89BRweeOjiems6-GKWfnMFIh_rvSipOgTkKJgE36bvyT_W7VyuN1bnfNENfVnPYorO4F-NFRus_dTYurudzAHbmxpOBu98FPOxFtgX4FUUBDQQ-1uiPIKQoDN6pKCVSTbRvDDT-7LHIYMdZ5Ortgi6N3SzxHJCzSY26nOKyFeTYMKQpj7htvLfgM6z_ZV9Kb9oDVofm0LjvK-ZlZVYw_5TMa0orQTxJXJM4YSCxOpeCR5uIi4g6sCytuyTSv_FQrlK-UtcJ0yEPrTlxvky24npDY9M4SuVU236QFSiU-QiLKjCP_2v4IF0xFtdhAAFq4KEmH7WucPfThb0Zp81-UvHVvQ45XZXleoPXvWXXtN_KZh_JA7sBluOP4XZbVyaZcdEbt7vMuruz1lxO73Zd5XbgkSIZ58lT_semeJF-r7LsZi5B2_bl7M6EJ15i-lwYAReC9im-lK0uZ39y9xF4RI1eyDsnpizGgScJygtO-DAgJYgWhFCmfRSVfFDyCmlnJyZj6AKrVDAX9LIYgZP7PsNvZnYHOPFZjnXS9peCrrunMMJh3EWqO6Ioni1dNFjY0LPKZ5wNBsjH8Y5rHqrykaDIKItlyok0BY2XMBAcITR5sKbXqgRiYnPVn6_roXzkDXXv9mgoCvcMWOp6PZEpx4GsPZyzmeNVdrTCMzYqmrIgy2lZmgeUYt38MC_ukTxpBHj5y8sTaAAbBu54s3HiZPjVQMuxpBiHCw7j2AXFTOvz9OpvNaz5w1yJosKZoXb8ONgENr-C7ESVWBV-hDacBhPPv6MrLaSyLKDurf-86a2kmNCdA5aXvI9mAxKOMubpySaLt4Fi5E5ODynHjpKEElVWJtojogTWDYG-992pKXAu8Z4ble7Q2ACttl8JUsbq7wd9zHWG86lI0tceOh7frWGZdGEMPzZwa3CvqNHIR-VhUM6uXyj2pUb6QmsDetfpqj-MxPoeW9TdCliMqH6URZCo5Os47LxetNedlHNlmq4koX3iVCABb_ES0msR3RcE3zmKtq3CnqFQGPWI_RYnnGrzLw6-u_OUxAHfQS3f7e-Mbf1Arf7awNjETyY88cVpdwNOoloKIF84wtYg0)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSCEOu35HyiM_BE7MdP8qcTS_8qoFxP4V3p1Zwz7C3AfTzO0bqmqbKoeR1faVWKbYvR1mSOQyx8JEVN-0j188eSenZVRA)

The function **set_field_type** declares a data type for a given form field. This is the type checked by validation functions. The predefined types are as follows:

TYPE_ALNUM
: Alphanumeric data. Requires a third **int** argument, a minimum field width.

TYPE_ALPHA
: Character data. Requires a third **int** argument, a minimum field width.

TYPE_ENUM
: Accept one of a specified set of strings. Requires a third **(char **)** argument pointing to a string list; a fourth **int** flag argument to enable case-sensitivity; and a fifth **int** flag argument specifying whether a partial match must be a unique one (if this flag is off, a prefix matches the first of any set of more than one list elements with that prefix). Please notice that the string list is not copied, only a reference to it is stored in the field. So you should avoid using a list that lives in automatic variables on the stack.

TYPE_INTEGER
: Integer data, parsable to an integer by ****[atoi](https://linux.die.net/man/3/atoi)** (3)** . Requires a third **int** argument controlling the precision, a fourth **long** argument constraining minimum value, and a fifth **long** constraining maximum value. If the maximum value is less than or equal to the minimum value, the range is simply ignored. On return the field buffer is formatted according to the **printf** format specification ".*ld", where the '*' is replaced by the precision argument. For details of the precision handling see **printf's** man-page.

TYPE_NUMERIC
: Numeric data (may have a decimal-point part). Requires a third **int** argument controlling the precision, a fourth **double** argument constraining minimum value, and a fifth **double** constraining maximum value. If your system supports locales, the decimal point character to be used must be the one specified by your locale. If the maximum value is less than or equal to the minimum value, the range is simply ignored. On return the field buffer is formatted according to the **printf** format specification ".*f", where the '*' is replaced by the precision argument. For details of the precision handling see **printf's** man-page.

TYPE_REGEXP
: Regular expression data. Requires a regular expression **(char *)** third argument; the data is valid if the regular expression matches it. Regular expressions are in the format of **regcomp** and **regexec** . Please notice that the regular expression must match the whole field. If you have for example an eight character wide field, a regular expression "^[0-9]*$" always means that you have to fill all eight positions with digits. If you want to allow fewer digits, you may use for example "^[0-9]* *$" which is good for trailing spaces (up to an empty field), or "^ *[0-9]* *$" which is good for leading and trailing spaces around the digits.

TYPE_IPV4
: An Internet Protocol Version 4 address. This requires no additional argument. It is checked whether or not the buffer has the form a.b.c.d, where a,b,c and d are numbers between 0 and 255. Trailing blanks in the buffer are ignored. The address itself is not validated. Please note that this is an ncurses extension. This field type may not be available in other curses implementations.

It is possible to set up new programmer-defined field types. See the **form_fieldtype** (3X) manual page.

## Return Value

The functions **field_type** and **field_arg** return **NULL** on error. The function **set_field_type** returns one of the following:

**E_OK**

The routine succeeded.
**E_SYSTEM_ERROR**
: System error occurred (see **errno** ).

## See Also

**curses** (3X), **form** (3X).

## Notes

The header file **<form.h>** automatically includes the header file **<curses.h>** .

## Portability

These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.

## Authors

Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVbDqXdJI3vS3m17Y55JwYBefEPNHVd5LVWJguQWj_UN7GKC8Irg6gmqEn3jK22JUvwoKuAAC7xpo5wizqREXJE_Q-rAR12QUeuVc77W1In_Hp-9GyRLZl5XzgBe6UzZuPEN13sqgFfY3FE6UIpvticqNEyyLW0Y_Z5XbrRJFoZWkZHOkaOvETp67cai2IS8FPfFcokm4M4ehdRy985Iy9uB53lNxDEUbGfOElAHBzLJn3IlWgYP5PyG-4xo-9_ZELfSNAQE1fIMFlbheollt_UqrTBflV1JXZtEl2IJjllvkJ-E3p6VpH9vltN5c8_mpGmACkiKLUPyk-s-3ovj5vImQzBjKIzyfkKYU4to9JQKaOvhGR3srmuxHjp8xGPsCEG1iV7WkMJi_ZEgD6-Gpr8k7NPKDle-0kLibohXrUoxBwP9_ciPV7gLmMEl4oaI8U1MdNFxyClYG9QT_2eSVXap2Vf0LYFTxMY0v7FW1jlKqVaKoOCrU-VxoVOeoGXhyBmKLeNynslG2y_l86d9ZFkmUgYryqZt8u18P1cX6u5R7XF5tl1IvVgS9gyQsMlscryhMb3ME_E7S6lVqKkn-7WBjytTruttM7zDWl4vQYvxRJO63HCvVRT3MgvW_-6ev7CGwxkM111pyXurn9CC90ONndDHppYF53RVjm_VAXwO1F0cPE1aPuBIdhtecQYQjUH7jE9xN71-sKdCU9i9QklUCrQqiAxXXEEEyy6gS_oom1r1zC7NE80F3fF9TkVVcValw4wYmB1WlNMdzGo8H9BIs2SAbNasM2MsgH5eMhR0Oybu7Dbxq94iZcF2FK_PoZRS_gjao1dEf9DfUKhKzanXsyrrVLucVKTg1kuS4CLte0KhTWYdQH-JZHUoRN1TW14kSJHfYvVfK8GvRcgyS75BA1tN8UBG6x8E01CHUVsy2MVpK-bZgHOqVpyQ_heKHATmstGMblnqI-M_khtnA8DGhj4xo_4-B__-1F5UYwUm7MjC-JKw_NDtxUirDAS6D4j0NjEf0C_TkcbUUO5YqmZOdcA5MVPtGffl5khtej3GCql9hO6Q0fUYn9z0_memUGHoOKQLJyZK2tcuxTLsnC3hNFhqRs1AnVQQXZ9R8Db1iUKmpZqGVcFSdlKNAMQVO_-zHPSrWATc12WrMZCUgo-nLiibLeVTPf-ZV_UIYf9vWgjDnuT-KXAI-zAvVOVJ1OgLrCx73hcsl4qq1ayv4pEsS99AqlBLU71Dzw1UaMIUg4kud4eKOjhi0Fdaialiw_0jEIKjDTxNcccR1AhYIPTd8IY6zaIWb7uMLayVhjLU_Qw6BbRWRlYMeY11Zn-QF7IPIJLSw33ie1oNb5qobxejJ-w6azG76HPKLULsHxDUTk68t2DRukI0sJ2VAvC8xrcRtUpoYqQBos6KpFU84MghfwaFlJbPuDvaB1EZFbmPmMlOh_dEXAF_QQuJaQK4APaacdHeRk_9C0WksJ_P5-OV3bqzf9AqOYXnKmgssKw3pceVEJjUFPc8Wn6GKBta2u44k_mB-mmhxokbsF1XAWJ44Vt2XjGoovERfnhV3rgrTdhnvauD9Q1jDxzVs1Xeqi5qR9sWEc9fB_hXiWBzsPi9s7qTuq7rOy5U6DUBmUlyLU4yGZksXseFWmUC8xOIn3gciAhXswSEW9wqxL361NFWMka-6l1bWibxy5w-uqq2lHDjOAB1Nh8WzMPJ99PTCQfduRtPyS0fgh3H-ogeF-2HfV6nuWAsx9wZXYjzNbwGLau0aoYaxa8ePXjjLw-2ta4w57ojp4D7i0QEp8qPrkLCuJftLZDO63Lmogf4ckNUqBFTF7pBnBNA3RKHl_bZyZoYiKSAUMHpOntuUG7nKzAo7WLB_JJM0rNgTeU8prY3qmy1G7QHP5mIVjFdHZoh_NIdh2nYWSe5U9upNdQZazjyqLeTQVouYbczrhIlTY1Q53vnATA8JFqMkPE_Mgv6C8FkX5gwMXwUNHQNg_9OinLpzHpm4rYd65FCuCxuahir7VKRdpsaJhvX2s0Y7uomMMl1hC1yrqa8df_hIv4foPz2F0Z8_y95XsyX0wnQW8a4hi0gnrodFn2RWeGa8duwh3wKx5I713EhaEdHAGcm2RZABBvNEb4aqD7SbpAVE-ZCVodNdPR1LSvqWaL8xeEUd79_35G9FC8QUKcDAaasRb1zPFx9V5Qr5Zlho3WR7VFoJNQNBjSIApQ-L0gmWPu0LWQsgQ6OPbRcEoEj3zS5zGwlVrH8vgSMz2OEknBzoOV4yJWjj5rHQypoJPFn1411OsWb0CwZhvWUHk6gXyy2wQjeqil8J_93YxOqvOz6apeLaZFzA9R0e5KCr-Ux6tcR73zQ3lDLJGOx4ksJQ5uH5MzKMPnl6xXVU9BVyBnnqU_SgUNct4EHRi1jy8qTOMpkv8Z8Md2Y4OrHa4tG0zc2D1LwoyhM_J4vxulSS3PQ7uixNKcc-3ZFWxAs3FpGOOJbDsCl21ja2yk5fY&opi=122715837)Learn moreReplayLearn more