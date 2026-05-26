---
title: gnutls_openpgp_privkey_get_subkey_fingerprint(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/gnutls_openpgp_privkey_get_subkey_fingerprint"
---

# gnutls_openpgp_privkey_get_subkey_fingerprint(3) - Linux man page

## Name

gnutls_openpgp_privkey_get_subkey_fingerprint - Gets the fingerprint of a subkey

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_privkey_get_subkey_fingerprint(gnutls_openpgp_privkey_t** *key* **, unsigned int** *idx* **, void *** *fpr* **, size_t *** *fprlen* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEDZ8FgQjcCuTWKFAkjp-JE&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605864073227211&adg_ctx=a-334595a0~t-ikj1&_x_ns_adx_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=605864073227211&_p_rfs=1&rank_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&viewability=0.91&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=RICQ1fAFfK97TH4HEnePwQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605864073227211&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605864073227211&adg_ctx=a-334595a0~t-ikj1&_x_ns_adx_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=605864073227211&_p_rfs=1&rank_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&viewability=0.91&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=RICQ1fAFfK97TH4HEnePwQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605864073227211&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105460310867&adg_ctx=a-c6c0aa8c~t-ikj1&_x_ns_adx_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=601105460310867&_p_rfs=1&rank_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&viewability=0.91&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=RICQ1fAFfK97TH4HEnePwQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105460310867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606058823142727&adg_ctx=a-2993a6ab~t-ikj1&_x_ns_adx_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=606058823142727&_p_rfs=1&rank_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&viewability=0.91&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=RICQ1fAFfK97TH4HEnePwQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606058823142727&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104442083155&adg_ctx=a-35290d84~t-ikj1&_x_ns_adx_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=601104442083155&_p_rfs=1&rank_req_id=7d68c55e-ad7d-4a50-8893-73c83ed772f2&viewability=0.91&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=RICQ1fAFfK97TH4HEnePwQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104442083155&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQXwkex61mL9h67FS7JMERfxKslhZYxmr6f5C8Koak-d1L4Q9zkBpcsvDRaqMgwPs0q-x2ZKoMRNyoQ_pEPfmkk8pskJw)

gnutls_openpgp_privkey_t key
: the raw data that contains the OpenPGP secret key.

unsigned int idx
: the subkey index

void * fpr
: the buffer to save the fingerprint, must hold at least 20 bytes.

size_t * fprlen
: the integer to save the length of the fingerprint.

## Description

Get the fingerprint of an OpenPGP subkey. Depends on the algorithm, the fingerprint can be 16 or 20 bytes.

## Returns

On success, 0 is returned, or an error code.

## Since

2.4.0

## Reporting Bugs

Report bugs to <[bug-gnutls@gnu.org](mailto:bug-gnutls@gnu.org)>. GnuTLS home page: [http://www.gnu.org/software/gnutls/](http://www.gnu.org/software/gnutls/) General help using GNU software: [http://www.gnu.org/gethelp/](http://www.gnu.org/gethelp/)

## Copyright

Copyright © 2008 Free Software Foundation.  
Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.

## See Also

The full documentation for **gnutls** is maintained as a Texinfo manual. If the **info** and **gnutls** programs are properly installed at your site, the command

**info gnutls**

should give you access to the complete manual.