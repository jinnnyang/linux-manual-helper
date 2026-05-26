---
title: x509_name_get_index_by_nid(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/x509_name_get_index_by_nid"
---

# x509_name_get_index_by_nid(3) - Linux man page

## Name

X509_NAME_get_index_by_NID, X509_NAME_get_index_by_OBJ, X509_NAME_get_entry, X509_NAME_entry_count, X509_NAME_get_text_by_NID, X509_NAME_get_text_by_OBJ - X509_NAME lookup and enumeration functions

## Synopsis

```
#include <openssl/x509.h>

int X509_NAME_get_index_by_NID(X509_NAME *name,int nid,int lastpos);
int X509_NAME_get_index_by_OBJ(X509_NAME *name,ASN1_OBJECT *obj, int lastpos);

int X509_NAME_entry_count(X509_NAME *name);
X509_NAME_ENTRY *X509_NAME_get_entry(X509_NAME *name, int loc);

int X509_NAME_get_text_by_NID(X509_NAME *name, int nid, char *buf,int len);
int X509_NAME_get_text_by_OBJ(X509_NAME *name, ASN1_OBJECT *obj, char *buf,int len);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHFfoBvEa4yrpmciNyxehrI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikiz&_x_ns_adx_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000039&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mOJuHEw1ZH4wj0ZSRTnD3Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikiz&_x_ns_adx_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000039&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mOJuHEw1ZH4wj0ZSRTnD3Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605864073227211&adg_ctx=a-334595a0~t-ikiz&_x_ns_adx_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000039&_x_ads_sub_channel=other&_x_ns_goods_id=605864073227211&_p_rfs=1&rank_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mOJuHEw1ZH4wj0ZSRTnD3Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605864073227211&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601102591845303&adg_ctx=a-8647e86d~t-ikiz&_x_ns_adx_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000039&_x_ads_sub_channel=other&_x_ns_goods_id=601102591845303&_p_rfs=1&rank_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mOJuHEw1ZH4wj0ZSRTnD3Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601102591845303&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606482548529176&adg_ctx=a-ba3ac542~t-ikiz&_x_ns_adx_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000039&_x_ads_sub_channel=other&_x_ns_goods_id=606482548529176&_p_rfs=1&rank_req_id=59b38f94-7d80-4061-b787-82ad0c79cef5&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=mOJuHEw1ZH4wj0ZSRTnD3Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606482548529176&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT32usWkCEAhT4pAkt_RipqPu1fBu1y_R0eVFY4FtqJJ8U0nJcTjCMrr7BZj6HjXrj_aV0MpZtAgrYk5ZPf_HCzb-8HNw)

These functions allow an **X509_NAME** structure to be examined. The **X509_NAME** structure is the same as the **Name** type defined in RFC2459 (and elsewhere) and used for example in certificate subject and issuer names.

*X509_NAME_get_index_by_NID()* and *X509_NAME_get_index_by_OBJ()* retrieve the next index matching **nid** or **obj** after **lastpos** . **lastpos** should initially be set to -1. If there are no more entries -1 is returned.

*X509_NAME_entry_count()* returns the total number of entries in **name** .

*X509_NAME_get_entry()* retrieves the **X509_NAME_ENTRY** from **name** corresponding to index **loc** . Acceptable values for **loc** run from 0 to (X509_NAME_entry_count(name) - 1). The value returned is an internal pointer which must not be freed.

*X509_NAME_get_text_by_NID()* , *X509_NAME_get_text_by_OBJ()* retrieve the "text" from the first entry in **name** which matches **nid** or **obj** , if no such entry exists -1 is returned. At most **len** bytes will be written and the text written to **buf** will be null terminated. The length of the output string written is returned excluding the terminating null. If **buf** is < NULL > then the amount of space needed in **buf** (excluding the final null) is returned.

## Notes

*X509_NAME_get_text_by_NID()* and *X509_NAME_get_text_by_OBJ()* are legacy functions which have various limitations which make them of minimal use in practice. They can only find the first matching entry and will copy the contents of the field verbatim: this can be highly confusing if the target is a muticharacter string type like a BMPString or a UTF8String.

For a more general solution *X509_NAME_get_index_by_NID()* or *X509_NAME_get_index_by_OBJ()* should be used followed by *X509_NAME_get_entry()* on any matching indices and then the various **X509_NAME_ENTRY** utility functions on the result.

## Examples

Process all entries:

```
int i;
X509_NAME_ENTRY *e;

for (i = 0; i < X509_NAME_entry_count(nm); i++)
       {
       e = X509_NAME_get_entry(nm, i);
       /* Do something with e */
       }
```

Process all commonName entries:

```
int loc;
X509_NAME_ENTRY *e;

loc = -1;
for (;;)
       {
       lastpos = X509_NAME_get_index_by_NID(nm, NID_commonName, lastpos);
       if (lastpos == -1)
               break;
       e = X509_NAME_get_entry(nm, lastpos);
       /* Do something with e */
       }
```

## Return Values

*X509_NAME_get_index_by_NID()* and *X509_NAME_get_index_by_OBJ()* return the index of the next matching entry or -1 if not found.

*X509_NAME_entry_count()* returns the total number of entries.

*X509_NAME_get_entry()* returns an **X509_NAME** pointer to the requested entry or **NULL** if the index is invalid.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[d2i_x509_name](https://linux.die.net/man/3/d2i_x509_name)** (3)

## History

TBA