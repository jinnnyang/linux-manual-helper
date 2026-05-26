---
title: "obj_txt2obj(3): ASN1 object utility functions - Linux man page"
source: "https://linux.die.net/man/3/obj_txt2obj"
---

# obj_txt2obj(3) - Linux man page

## Name

OBJ_nid2obj, OBJ_nid2ln, OBJ_nid2sn, OBJ_obj2nid, OBJ_txt2nid, OBJ_ln2nid, OBJ_sn2nid, OBJ_cmp, OBJ_dup, OBJ_txt2obj, OBJ_obj2txt, OBJ_create, OBJ_cleanup - ASN1 object utility functions

## Synopsis

```
#include <openssl/objects.h>

ASN1_OBJECT * OBJ_nid2obj(int n);
const char *  OBJ_nid2ln(int n);
const char *  OBJ_nid2sn(int n);

int OBJ_obj2nid(const ASN1_OBJECT *o);
int OBJ_ln2nid(const char *ln);
int OBJ_sn2nid(const char *sn);

int OBJ_txt2nid(const char *s);

ASN1_OBJECT * OBJ_txt2obj(const char *s, int no_name);
int OBJ_obj2txt(char *buf, int buf_len, const ASN1_OBJECT *a, int no_name);

int OBJ_cmp(const ASN1_OBJECT *a,const ASN1_OBJECT *b);
ASN1_OBJECT * OBJ_dup(const ASN1_OBJECT *o);

int OBJ_create(const char *oid,const char *sn,const char *ln);
void OBJ_cleanup(void);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C3QpTJQAEar_3LpqK_tMP9drlwQ7n-9uEhwG25MOEwhUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE5AFP0Ep4NwSs8OWlyPxRATK2vnN_QmwpdpZyur8tUDRRppSUzq9A7cAhj7tDSON79UvGZWfkrfSP_8xO0nH6lvtZUa-O04CPQkp0Ah-m3idchab05wQPVvNpQdwwk3Ui0Uz1YugNEKtWKJF9iNBAsQkYSfOBrqJgaRSt6j6zZ4JbaXIit8KUtAuwD4JpTD9DglL3tGSBm6R-w_ZxQ9Amun7t_F5Q9TQ9yly7wYwv3z5vjpyBu5ICnEhvx3uPteVQSxLCwS9_lYz8J4XhzleMMih8QyY5PeY960R4hDdl5BCh3wkkvxrABJPml7TRBYgF3pPPkVegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliao_3ZuLWUA7EJVqm4zBkGu5iACgGYCwHICwGiDA8qCgoIjt-xApXisQKQAQGqDQJKUMgNAeoNEwi6pYHauLWUAxUahX8EHXVtOejwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAoBDxQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI_52B2ri1lAMVGoV_BB11bTnoEAEYASAAEgL-T_D_BwE&num=1&cid=CAQS5AEABaugfRVZ_Q8ZDRqqpH453pw3R0NYaGTECgd70CTHUaXAKX7umXK-pK_2yQ9Cbnxi2r3RphYcXEtM3k2YWDHZWuhnQmSUQtweCjNFaEI6Cv9VxkP1oar67uB7o2-cssdBPgtFzmP6RW_Hq1imakPBNCOZmnlgNp1yvqDGA-BXbdnCvEM10i-YHgSnAWE4KxkQNErtdOqPQdYFM4fLW5osmNPytG6O766yILfDYXmMP5iyPheUhuZ3-uSxaUTE4x9gPst_t79orWE6dk6dFpiHRh8W-oJQInyXYuaMBlZl9qW0rHAYAQ&sig=AOD64_1Xoz_P82TfO_D1FtjDzC8PspIVXw&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D193651405587%26utm_campaign%3D23390833118%26utm_content%3D805131076696%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23390833118%26gclid%3DEAIaIQobChMI_52B2ri1lAMVGoV_BB11bTnoEAEYASAAEgL-T_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWJPblVNcG32qAhOhSEbN_5kF815--SOcHfErnxp4cZ2eyKcHworGGae4-TQueDobkEFNTe1NmBloMWFrzbOFrwGNvV700tOLSIvNZkO3Qi0yrV88oEBl6Of7potLZeMJs0UMPrtCBxO2cCWmpN63Ib2LwU4zYDr3fqJKMClnCZUYFjtjjgLTqgJlWyZ4C4GrmOANepLoC7eWo6-w6gXO2RivWHg6TdM5qdx2brobYNVBczGttnhD9Ua5NPVv047OJVvKTU0No2ut5rk8gZQa8RUacO7BrtX6aksbMbZBMonCakUbVQArfBQkjKIXbXWVH1sHw7EB2aSPKhEVJo035neQGukaiuRfw7z6nCQhZgFZSHquz_U5n0nYkJkNS27fP2RBQwxvtijl0WwCP8I2o8_Y30zNVSlAW4NnoVhndg8wAox6UqDBeNAZiWtQ9z9QwJI6jz8f2Qhp1m7lLfQpq0XlgIAMTYB0t_LvWJR4iOTMrlx_EfMCgXhXglyQ5QabIhfP667XyQyZh3Tj-SvkWXJ8ee1oAqOXLKiWfQXis255J98REn47J64EAeQYnESSwaBXXlDxk_bblSHUvOwOa5bMSDbSRR-l3tF9EfUpmnhEMt2rcl4nG2O2KH9l_2dfMne6Qkfo1ibhS06y8G_g-Apy7LFYBa67vo97ssjmzYD11m_KwOUOlIMRYLMCJH3PMBgJ16AXQwFiGPC094hbnB_La0THfDzz8FcFEMoFTlRc_VbDohPk3S1tLefavbvjl-b6wcdVxwzsOcAfog8VGqeBlEX_EKATj1xYkyW-f7_PU65nRj9BwdortHG3ZyC2-t6JOjhJxvrokhjvn0mg0InRo60uwKexINzddQ3oQktlTb0nXMS2oKMvS4Fm1znb53hKCstRPrgUpCRBGg1wDyDWXWS_ho_co8o5f0QV1UKnYEMF9ICHeuJYFtRzgTeaPYG25Eu4-m95HpSyL_32td13ev1MwT3i3fyGfJwGIgXcpakai44bYxc-SowpqiqLRV5hkXwhaE5LmRJSnv_biqv0od-PS62M-xG0ZVATTIXlt1apwqSGUQEGSiNWLBQ-o_w4b4Iap378T9A7kaVbiJebAGCqYGgFS0LAuN_HbBSX06ERB0cNmuJu1MRuS7uF1ZDTyxXRW-zxK6etU6OndU3yQk28NA3KcbhBbs-jOfWBSFm9r6_uoNl906R_9o-sl_tNSZsThZu9o0VNR9349k9uk0BCU9IU1E6TunazhH3-Bc-RQGXJVBDJMTPbbuATj8bkZCVB3pQBuGWxklxek9oREx9YN9H93NZeH4aaGGcXGY1zzXElOrdOJlJe2SGNVGZf54R8_aLgHYjeNbaq4Z8Mx0j3ouboH9a4iwHpo2aJ2Z83BrRtPKrr1HN1oQLX1BYBJYq8JJDMkNw1vn9RR6eDa_fB-sxIa2N9wzpE3vlJ_OXyJlgc3Deh1GA6OtRcW2skyIp0sxVCHsBK9ax5ne-vglHtgfXihwASxXoQquPPyvcuYX1CwcnxsADf99nHvqC4287Y9sxuBqSPGGtX8-w4NaPGt_bNWgRwXpvrGiltWP9NqK7aWVxBOs3TsJGDsn-Jrpc6CGC_H-RsNKyy_onj_nLVjAXmMoPb5nabLr6PKcZtVrge6bpnwhabdlZNFTA02GqCzUTVGuUHCMtF-kc7eozYfnB8N0e0G5F4RNA7HwIsvw3CZmeZKo2MXUxRsgqKnefi3DnlaSLe8vIduyUIXLat3V996hsh10D-s_K0AgNxgBK5gmQ45gdBIpgprvOR1QNFLfuw9q_Ja_1NltUUNmscPIhEmlAnwn66lrnMA7rN6nzscs0mZSb9cVCm-BNsRFgj49j4_GjoE10kRgmHbgCrd30ZsiP4QUTTz7P9mdTPNZDthhan5Yd3oXCNizA8lf8ULglj2CnosbUyt0eJH4jWCQKl_D6bYHePnggi32ovQgRLDZ9OzC0t668mGL0o1GLfdc_M-Z1kZlIcH639y1b-LW5dVsu4_xAojX4rvpiTG3Dfk2sPxE11Z8zSJbahqS-olgtrJWYFreLRSXL_XVpEzqfXeBpyqrfUjFjWDke18TbIS6AJHtYvVuTM2cyybUsoiF59faV5YrArW_6xq513GW--Uw_CA7Dvi2zMS4oZr-dqTdyNyPYyxtntnOIAXX-BMxAQk7dWbh30R28tUgBKibw2f30UZFty7Tx-WG1Ds15_1IJXQNgPMV74aIMkaGDF6RjUYyRqbUkUJI6Jas5tmeXsXDxI_Xz_cdCl25G8wEiqGqXgKbUZWDTfmvRmOghoN-P2KrKbYtYBJaMzrD9DPRqF1-iHrUOq1B3uJssqD8iz07v18pSbirUkDrHrC3cpm3hKzEPkbgHtm6toegPdHbo3vAnHdZjZl1-pSTV3IAmn-2RcdFwbRbzB0bJ8dq7kzdA8qOkNND1O_ryx0Aop-e9b6CU7PVc77yNoQHzXk4VG0Oi0C5-sutJ0v08FYFs9vdtCZ8gwnTCtY1KTGwVpZXE5Ao4dKFDHGZ3SgfqhUbhZst_v_amU0Iu-90aWU2X5D7HOVKOdf-72OaumT8529NzxMJKTCbo7_llgr91LTS4TWRsBpkAxQSU4mZnSO2TngI69lM-aS8pd6C55m-cO65RXgX54Iuo96BrBbAYTGYyLLRmgJI8MOafvqg8mUPqSqzwt7G8EoDdNI3UnrB6RhPdHIZ7zwbJqw2it34EAr87-K_qQDzRGpIvhphptHV_YisMA0_&opi=122715837)

The ASN1 object utility functions process ASN1_OBJECT structures which are a representation of the ASN1 OBJECT IDENTIFIER ( OID ) type.

*OBJ_nid2obj()* , *OBJ_nid2ln()* and *OBJ_nid2sn()* convert the NID **n** to an ASN1_OBJECT structure, its long name and its short name respectively, or **NULL** is an error occurred.

*OBJ_obj2nid()* , *OBJ_ln2nid()* , *OBJ_sn2nid()* return the corresponding NID for the object **o** , the long name <ln> or the short name <sn> respectively or NID_undef if an error occurred.

*OBJ_txt2nid()* returns NID corresponding to text string <s>. **s** can be a long name, a short name or the numerical respresentation of an object.

*OBJ_txt2obj()* converts the text string **s** into an ASN1_OBJECT structure. If **no_name** is 0 then long names and short names will be interpreted as well as numerical forms. If **no_name** is 1 only the numerical form is acceptable.

*OBJ_obj2txt()* converts the **ASN1_OBJECT a** into a textual representation. The representation is written as a null terminated string to **buf** at most **buf_len** bytes are written, truncating the result if necessary. The total amount of space required is returned. If **no_name** is 0 then if the object has a long or short name then that will be used, otherwise the numerical form will be used. If **no_name** is 1 then the numerical form will always be used.

*OBJ_cmp()* compares **a** to **b** . If the two are identical 0 is returned.

*OBJ_dup()* returns a copy of **o** .

*OBJ_create()* adds a new object to the internal table. **oid** is the numerical form of the object, **sn** the short name and **ln** the long name. A new NID is returned for the created object.

*OBJ_cleanup()* cleans up OpenSSLs internal object table: this should be called before an application exits if any new objects were added using *OBJ_create()* .

## Notes

Objects in OpenSSL can have a short name, a long name and a numerical identifier ( NID ) associated with them. A standard set of objects is represented in an internal table. The appropriate values are defined in the header file **objects.h** .

For example the OID for commonName has the following definitions:

```
#define SN_commonName                   "CN"
#define LN_commonName                   "commonName"
#define NID_commonName                  13
```

New objects can be added by calling *OBJ_create()* .

Table objects have certain advantages over other objects: for example their NIDs can be used in a C language switch statement. They are also static constant structures which are shared: that is there is only a single constant structure for each table object.

Objects which are not in the table have the NID value NID_undef.

Objects do not need to be in the internal tables to be processed, the functions *OBJ_txt2obj()* and *OBJ_obj2txt()* can process the numerical form of an OID .

## Examples

Create an object for **commonName** :

```
ASN1_OBJECT *o;
o = OBJ_nid2obj(NID_commonName);
```

Check if an object is **commonName**

```
if (OBJ_obj2nid(obj) == NID_commonName)
       /* Do something */
```

Create a new NID and initialize an object from it:

```
int new_nid;
ASN1_OBJECT *obj;
new_nid = OBJ_create("1.2.3.4", "NewOID", "New Object Identifier");

obj = OBJ_nid2obj(new_nid);
```

Create a new object directly:

```
obj = OBJ_txt2obj("1.2.3.4", 1);
```

## Bugs

*OBJ_obj2txt()* is awkward and messy to use: it doesn't follow the convention of other OpenSSL functions where the buffer can be set to **NULL** to determine the amount of data that should be written. Instead **buf** must point to a valid buffer and **buf_len** should be set to a positive value. A buffer length of 80 should be more than enough to handle any OID encountered in practice.

## Return Values

*OBJ_nid2obj()* returns an **ASN1_OBJECT** structure or **NULL** is an error occurred.

*OBJ_nid2ln()* and *OBJ_nid2sn()* returns a valid string or **NULL** on error.

*OBJ_obj2nid()* , *OBJ_ln2nid()* , *OBJ_sn2nid()* and *OBJ_txt2nid()* return a NID or **NID_undef** on error.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## History

TBA

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[![](https://tpc.googlesyndication.com/daca_images/simgad/13453215158435146535)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C7U6iJQAEapWiL4b2_tMPvKfO8Qiflu6GhwGq6O3S7xSl1Y-XjQ4QASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTbAU_QalkVMTmNgtbZYLU9sUjQdiOsG2Duwe5HbFwj_oP9UAIdlTtbgnQYIwhf7zvMRocvKTyGcSRvNerhajJfvh9Sqpt4xo-4NtCdb0I821bCukeZOGUkUT7qb-mEpi0FZcnjO9AX_uZ095lo4D8pzCdjmFg2QXymv3J3B5snEyFOO2AZ7e1ZClhgNr5SPpbFnUWd56qQixrkwMMUnCJALcUsqIJWB4GZdpmgUKxBxzdvihKwBB8ScVaRolFWBt9jiFP5L52Qn09Q-gny5kL9JS4IKWdAin1eX-SDIMAEwreU-8cFiAXYref_VqAGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKy7_dm4tZQDsQlWqbjMGQa7mIAKAZgLAcgLAaIMPmIZChdjb20uYW1vbWVkaWEubXVzY2xlbWF0ZWoZChdjb20uYW1vbWVkaWEubWFkbXVzY2xlc3gBiAEBkAEBqg0CSlDIDQHqDRMIu9CB2ri1lAMVBrt_BB28kzOO8A0CiA4J2BMN0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAABBL8kASCjkyNDY0NDU2NDQYAbIYCRICqlMYAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI1ciB2ri1lAMVBrt_BB28kzOOEAEYASAAEgJX5_D_BwE&num=1&cid=CAQS5AEABaugfc217gK5cqV_q0a1RdPVyGt75_29SbSpanKb-en7kZ6JRZVttSjb3JDeAvGhoO_ZUHslFn4BQBPBaENuFoJUhyvuPPfkJJ--Ac3_ik9NSakhhA-v2nAUxhsdJ6e3bT1DhNK6hklSpTq59hgvB3mXsrkAF4YMLnEL_A-IhuKTgx3idTF4wAebPsCsRNodZQYCTx6g84zCrVv4p2T3namv3OFOz2Y-PeF0pCVQpQ3LANC3CHuTi0TCi6fiNFbWy9PdGQy9Jpi066YSw-1qMhiIVs9GnVtL_DHqLFmVnQVjhmYYAQ&sig=AOD64_0AjXDxE9l2pW8HHfLOoV1TUh-6ug&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191115893698%26utm_campaign%3D23353480920%26utm_content%3D799220720635%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv()_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_970x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23353480920%26gclid%3DEAIaIQobChMI1ciB2ri1lAMVBrt_BB28kzOOEAEYASAAEgJX5_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXhPgQ6apIYChTX6GJ9u5Xbvxd7ZkLiSGz41ItFyyW2RneMdRLz6lLD5Zmp7BUt1ymBF7ctj73lUVwti-qYG0jr6GYY5VqTanT2t6qxoBrHYtCyoeQ04g_t1MAP6nRwuv16hp1oVj1kPjqzUATW8-8nHWu77_yMjVkZPMLVDrt4Dwr3u43RFx1Wcdf7oRpkVTUABqJLl-FolnhSnjoxXUg-qFecv9A0jqMNvAPRtr_IcrH382_xAtpgZgL2XtMu4iTE8lDEHZgUsIDOR1mgo4HfLujSx76iA7fWpWhKF9hXRoFzGZLOBJw9O8Ysm0vlwnoSIuZ3JqQIUB4rU9AJt_YqUzSr6aolzhcIXk97gUL8yC88Rnt-NxqBLECgf8zhTaGy6kZ_ErP1FQLYTEcbaR2ojPkxpZHwGfj5QeWYu_VXDz3fo6SEh9sI9tCSupbV1f0Xs91rC1ifsuHNM2Ol05VkpgHfIyGp7rjHFF3Lh14HljrgyagHnsx3Gl5Pi__XltjnjRXaHEpbvQL1tffQ-bhaGM4RT0zOmG9Xy4fHRNTRD_QzAtWeeHztT_8P9Ly6E86vgrsWvkVYmOyCeoT61afxruvGiTCRu2eEp0oHEsH8VtW8IKA4PyaaqlhPITp-yrUof5M6BMSLq8UiYqaK8KutqFEu8P6nr0yL_e0F6gfHhTXdibrqRJs7rSLPw84srRguiCwUHmOnNnMbbNBnnwZYByEVcLBLxw7Yqv9PO-p9Bg1mNKbpvGmp5NLdNwLb3ByXEIp6VbPxnmGFkMTVOot92A5MCEZDpQz_4q_0-jPFZJ25MgGa36RWAYQN8G99ZQFD6JMJR1wqdq5yBBBThThXbDpkRKy2T1d7R2cSEyX--LDQnzn8SXdNtz8PfADTEOjqiQmQsmm2WqcEEz--fX51WpHDuLzj35moBGJA434C9gvxYXqx-TraVueohzVNG0Xb9YUTIMOMCZVwjuadqhS4tQ6eCGvDufaNa2TGi2B-I_sOVanwnEwigMRz318etNfMdQcN815caYbXB-Mql_UfcwE4PKZa1wzPiTFZLoJnyFsdfg9iXkXnwrViwma5e_A_p6tidbUbxCGsqItGg2KNxHucZTnwkT7n_xEPNNdow0YhqA40MJ6haEgHHjpeVKRasIZ5uH2Vit-NyRmeqPKqcutePjzbwQgaLpPHoPgwBtxZQAYOpLifY5ztJmOE_1RMo3ofGT6JOf2LldG_nk8lFCeYaYbXpNV9Z-Ypmuf3x4iV1zwRNwbQuN2n-VVByfZTNMtNX31-oGcGMEbXnKrczK_2iCuKEDYk4-f-56KHkjNcnIBCQwqUap5IFkY-ABPcT_OHzDa4vkmZBEqO5T5HP9LJZhXgVWtCfRP6b6EJwqkrByduskkov_kyHuHmQ_CVH2TSX163rp3QwERt5n-cGM9cdZH4sXw250fnv46J7KV3K7nlL-X9QO_fplal3bToHYpC9nheU8vOUsTTLb-ZNdn3pDGzKUYYrqD8V0DHyqpTvrqpst5_dmxkKJw68Szgs-wP-Ovbu66XQCYCuVaR-UWPjvxF4VMTxY6K19rRbHE_Y23PafemFucAF1kt3vIuYre0OSWJL0dEm3Do6sD4Ew2_SqGtg_ptP7aIW_LoBiN-y5EC-7w5mKJC1c8jaF7HhAKIl3492Q7I3S1JEzDmvHi4pKc-FwRie9cOG4YyfjXuWvxXJFF7TlryjjUJ9sZ3MNXhUr4OntuPkfNG7L0pgr2RMnxNilW3EoH1GqryAhUsAntbRTMyoHp6yTNVoiX_6H6mrYzMHYirqY2woaDD6hR-jd4lSk5Snps28rwmupFABoQsapC332znn6cizpaK_ldbEYS2iGow6gg9sniibV018q3_m-NtP1Nfg7inMSkX6_Tj7B_9aCQ2JEkh2RhzPeHUxRzQgoOxwxMQiWvs0pjp_lDXhfNJbX6r3fIOL0kRZ52GfnFe5wdwWGM9SuUXDjS9V870LBemfp2e__VyjJDi-HVt02TLqfffsBDJEbQmDBA75-2BP2vMQrmSYruOS6DBh26UlZAe7WGq_JKsI-BCzMzLlWbyLud5bKTC7wdZSLl1G_LJm6tM9vvPp9UydKilNDveb7-4c104LEc2qlyA6B__tvqMdPSkQgwPCYjJ-YdwrEo2Gs1Dn-sTLmr06py7Vuax2TmN5kK_9nLoBkvXRGUI5Fb1_uP48l45iTKbon2a84p2D8prvvrQcgKJBQn5oLJpsfcbsVXCmINjtWtj_OfQ9Utc4en62tNJWzrQy5rJekhATVzW8OIWlxfQJ-giAWuLPSgHH9fPvw0xW68exbkJCxP6o7uL1rhRZEWjm3LxdoS6hAYzpsNG2-wwm4gHQQZelWls-w7JYnUx8xw9oOPhLYTIL-v_NNjgrAzySLZzLVhDH83MaPX2gKKBktg1CYGWnUSavsU0SVNqGS1msGVfp6jVa-1JsHs6cIxlvOcJestwFEYJh1nRTn1pbDxjBX556kM65wNsRFF4XUY6LXx2h2MiMagWA8t052buPANZT1W6oqCVQA0jytGuSyFck4JRKOfJatJieOC2jMgXS-1bFeY8xFoJ_nuMf-DubfcDmrogMidsGd1II5APsCP0grtZ-kbCHjvFWgCwUEk3uhRmzIHjxdgEbcZqkzKx4MgF_MLtktVfG0SGKIhmh2ZpBhz-7z30NnIMQgsXCIwLwQzsWsmefrafWYmSdT81Zt0BSa32Wr5mjBTL--gX85rOnU6sStJqQk0oxoyC_04qHn3kcpqE6k4ewuryrk8jmyihT_hkjasspccVhUSLNiJNYVsaA3ffLFMc3IjQEEPC&opi=122715837)