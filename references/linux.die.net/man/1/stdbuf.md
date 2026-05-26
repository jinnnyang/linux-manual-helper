---
title: stdbuf(1) - Linux man page
source: "https://linux.die.net/man/1/stdbuf"
---

# stdbuf(1) - Linux man page

## Name

stdbuf - Run COMMAND, with modified buffering operations for its standard streams.

## Synopsis

**stdbuf** *OPTION* ... *COMMAND*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CCZSpmDMCap_sBfChjeYP0evfkQXThYWEhwHyxIib2RUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE1QFP0B0wZTgqW0MoP_ZhRs7RC0u_YYLaIAD__2EMQ-fkzb_CdBXo6cnW0l-C5ZwdEXLN3cJugZa92pJo-cmv2UaBVFqLrzBvOYQmSnbYUY7Kd7_xqefb8v6jYJTUNBFfAR1zsYjIPekfrmrnbTZwtnJcJ_5I-lOpERTBu4Oi9YFzqlUIA3E2qkp4-u-VquH7145SurHlQxxWtVk_i-FjLDeVut9YryP0_3T766hwKPeBu8PtFh7PkyKvFEXLvdu8lwxI97PG57NNAjGI2gKe6-yRtfZUXc3ABLTy5pbZBYgF9KL90VegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlicgo6-gbKUA7EJVynMlZ205oiACgGYCwHICwGiDBMqDgoMjt-xApXisQKW4rECkAEBqg0CSlDIDQHqDRMI3JyOvoGylAMV8FDDBh3R9TdS8A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAACDC6kASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIn5iOvoGylAMV8FDDBh3R9TdSEAEYASAAEgIySfD_BwE&num=1&cid=CAQS0gEABaugfSNhl2sS15ku0mdqm0KT2wnL3xUotNGNkXJIsM1H0CssPvHGiybNiOjWryymPCleqE1wX1IOxB5uabgB50bXsojDEquapa7dd0ldHE92CEyiRmxIpAwAMYfoeY-LqPNbHHAslNCnerb-2Yg_MJQt_3_4VLxxW1BZM4nD8Ye_53DlVbGGfZ7nxmWmS74r9XoxHG_obFF3Oha3UfoCp4-uz34zyCQx95Xs0aPt72wGAXx5dpdBSY56U6p-1y1-zz3jo9GdIS08ucnhSA1_LuoYAQ&sig=AOD64_24udaoH0Di03-lwM0EmhAGtXptkQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737270580%26utm_campaign%3D23525806452%26utm_content%3D803370286792%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMIn5iOvoGylAMV8FDDBh3R9TdSEAEYASAAEgIySfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXvFZ7wIONewHgW8zd5CzwnB70RIY7sp5q0S_t6mm1OtF6YNXFFFJDMdW5RP7mRgwJvU5LF4GKGn8OHr77OW6shMfRqvALLI0PaoJ9os4HnWj_ll_-OfJKuZ8fBc5c0tDX5w8MpN2oGhaJb_cOB3S0XcWHHtmNE2FRO6EEB4uH29lbZ4u5MuFpSlzA_ox4zttT4eY_W6BMgy50akR3zwxFoglvlNTaBzLWW4qv-T5Hzr-xEOL2eITiNqIn-nUGxlTY9MTx_9vIKzH6QEE96fmbWX7u78LejaaBlLVmKI-JzpRDQJSBXCcJu02kE9hxOLMovCJ_X7p4JA_-FBjTNefKX-CclFuu0ewthFjKLJA-V1QJ94xv6-1_qDOe57YBFFlQXMu9kPfG2o2R5XaH9igay0s3Y6d1zifegm0bz62P18FFbvtQduTQJS5sjrZMTAfrTwLdUCIz84I_ipNccKD7Pjp_XYRrsmh272JlxZfyo4SUKfsSZ1kULQTEpxboV1Z8GcVTCYsrFNcg5CHD7mVnE0Jk4FiEdvDDhTm9TZ2oUEZ2S9ERRla8RmDf3ZtJh1BfFhzMzymn4JFm_3c7QUa1O1BRyMLPlfLuomVI6_WIEfQa04iwWfpzqOrf6hsapF2_IU1CrP440SL-NPXxey4Znop7BJ20DS0MkWegWKoDecCVytKxuJEF52zXUzkUE5rATvOMlRoy6H_bW_oy9-r_Jcknbogx-fajDn17AAKeuky3nZpINQLHDo7EokBELih9NFJOzM_7KB9JcHGlcEV_An3Y_o7zIy0ucgxF-Rw_ltsPInBmwmwkE6_4NueZGtI20Cvs_7-zLEVW3TMgOCduiO_8cCfjfVipmxJqiMPTBW7_yTwx0qexJXvKLIRQJFSwhrD7CURd4K7Kr6D64oP1_JvKmFWiz2YJmwOCLEci5HcdPCLLgWJU6HmuRye9uj4Dai151aeeQkogiJSL-pyMkAhGapgVFP4lDl3ZJL72la0XH4FByfeqDjy5ky-uhbgruuDC8N9Bu7LFCXInaIjY6xkAgxoIxVo-ZNpSIFhh1TqS50Nq5O9--ru8LMgoI1WzkJhZAK_i-2qCmf6JQJvwSugl310XY6qUMkTQbfIfwUs0xNGhaA6HEp-2NgAeX5BhiTpvB2v1OLZbjM9yZq5xS4ItXFpgriIOKaSILfsoLRAG1yB2GMiXX9S9cYFW9SHcOejI33Mc_KvUiK-UvCgHcmfYGI86iN-Cz_5mulXXm_r3Ptt31x1m51s8J4avdSPDTqTitjvdrS_KfZ_U2y0VknPhtcuxQP8DUvFIv17aZP_9ThLA18z41wNa5yeLaYW9D5FRQj0spKbBdxw0NqqotUfrceZZiaYB73lfZ2VmmmgTVJVCmBs2u-UEKCEDFMRlzjJTuSK3n_WO7-V4zLNSMiKvsDLhxiZyujldKzNbiayPTlqhDowgEZhG_36rqDW6DuFAj72PaZ7R2U90FmG0AeyC6IITd7inQVJG51Z1Vln3on1MP4bvqZXJCBMwg9vrFteeZVTK5BZOThqxlwD0JFSrIAHrISwlfgyaFkpATksnbADoqswK3HkmiiPmrYarOTNAAyH__oT4lgTFIqMmIDwAnx8gCd0v2FZORX5zKqD2nPsw8iemU36EtH_9qYYfJ0L6hK_BLrMH3al506gk6Lhg7VT_d7pDyRCieYV-XBXZRB1o-jJykYRZZifEHEmAst8NqPhhq6HX8vLeDdgDAdmTHNs1ezfHDugcaeuPdx1TG8KtyQFS0_XacbnIiTI3c6VGVwpK_uD73DoegHKPvOgzVUU8E_t4xKh-t9Dt-PJ2P0g5s2P2sG1r18d7uLIjztQYs8HQHQY5XpkH42m7SZX_m02Ghqr9nTVyZqSDuPiutXCnSSsZXtkRpb-stzhJ0-GXTEnNywfKrAuYnOqLIJjgtaJBGcU3D6C1mm7xai-HyCieqLG6UbMedn7Wa5XDNzS1aet5WI6f9KB8GBofq8k_VGCKLhNNGIs0mmpU0gBJRnaZ3ZcfbT1XTZOc0gdHNM7q-dCfU77OoHcwqxC6E2hR_jcZyZusZrOxRSGkLStCZ6MF9HdvHPXO2SG5rsYemV2_unFZsbO-QSoO1GV0TPtWQH__nXWiwpu8bKAfB6oN_l93Wphd5xLoEBI0C2aukGYiC7tfmUMf3eXLFQTeaYiBFaqYiYl0je1UKyiyXzl7sK5TxxdrZlPeMQsrdWM00Xjt7Lbw5R9TXKcEYLJFC0ULboJ3p3qTv0-5IahmPWyoGsf-N4MqgykqBCKiN769Yp36S2anWrorjoElbDfvmEEJ2bGTFacF-CQEHU-TYzVIBg7DLgb8D04fX7Id6y5VV_uH5NAXCZPw6uAsff_ORAmjn5B3bENp0&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRB2VoGjD5qNYqVKPdoi-SLTUKI1a7q42Sd3yFqz1ngC3l9heweK5tmaEwnTSBO17N0QG9Ju-B6tSuS1BP7nmRDQkNv_A)

Run COMMAND, with modified buffering operations for its standard streams.

Mandatory arguments to long options are mandatory for short options too.

**-i** , **--input** = *MODE*
: Adjust standard input stream buffering

**-o** , **--output** = *MODE*
: Adjust standard output stream buffering

**-e** , **--error** = *MODE*
: Adjust standard error stream buffering

**--help**
: display this help and exit

**--version**
: output version information and exit

If MODE is 'L' the corresponding stream will be line buffered. This option is invalid with standard input.

If MODE is '0' the corresponding stream will be unbuffered.

Otherwise MODE is a number which may be followed by one of the following: KB 1000, K 1024, MB 1000*1000, M 1024*1024, and so on for G, T, P, E, Z, Y. In this case the corresponding stream will be fully buffered with the buffer size set to MODE bytes.

NOTE: If COMMAND adjusts the buffering of its standard streams ('tee' does for e.g.) then that will override corresponding settings changed by 'stdbuf'. Also some filters (like 'dd' and 'cat' etc.) don't use streams for I/O, and are thus unaffected by 'stdbuf' settings.

## Examples

**tail -f access.log | stdbuf -oL cut -d aq aq -f1 | uniq**  
This will immedidately display unique entries from access.log

## Bugs

On GLIBC platforms, specifying a buffer size, i.e. using fully buffered mode will result in undefined operation.

## Author

Written by Padraig Brady.

## Reporting Bugs

Report stdbuf bugs to [bug-coreutils@gnu.org](mailto:bug-coreutils@gnu.org)  
GNU coreutils home page: <[http://www.gnu.org/software/coreutils/](http://www.gnu.org/software/coreutils/)>  
General help using GNU software: <[http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)>  
Report stdbuf translation bugs to <[http://translationproject.org/team/](http://translationproject.org/team/)>

## Copyright

Copyright © 2010 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later <[http://gnu.org/licenses/gpl.html](http://gnu.org/licenses/gpl.html)>.  
This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.

## See Also

The full documentation for **stdbuf** is maintained as a Texinfo manual. If the **info** and **stdbuf** programs are properly installed at your site, the command

**info coreutils aqstdbuf invocationaq**

should give you access to the complete manual.