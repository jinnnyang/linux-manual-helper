---
title: gnutls_openpgp_privkey_get_subkey_id(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/gnutls_openpgp_privkey_get_subkey_id"
---

# gnutls_openpgp_privkey_get_subkey_id(3) - Linux man page

## Name

gnutls_openpgp_privkey_get_subkey_id - Gets the keyID

## Synopsis

**#include <gnutls/openpgp.h>**

**int gnutls_openpgp_privkey_get_subkey_id(gnutls_openpgp_privkey_t** *key* **, unsigned int** *idx* **, gnutls_openpgp_keyid_t** *keyid* **);**

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEDZ8FgQjcCuTWKFAkjp-JE&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606482548529176&adg_ctx=a-ba3ac542~t-ikj1&_x_ns_adx_req_id=84335360-9ee9-4660-bd81-5fe030705672&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=606482548529176&_p_rfs=1&rank_req_id=84335360-9ee9-4660-bd81-5fe030705672&viewability=0.87&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=b2Ta6GoV3qr0dCp_eGp5FQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606482548529176&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606482548529176&adg_ctx=a-ba3ac542~t-ikj1&_x_ns_adx_req_id=84335360-9ee9-4660-bd81-5fe030705672&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=606482548529176&_p_rfs=1&rank_req_id=84335360-9ee9-4660-bd81-5fe030705672&viewability=0.87&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=b2Ta6GoV3qr0dCp_eGp5FQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606482548529176&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606201630792306&adg_ctx=a-122c1d6a~t-ikj1&_x_ns_adx_req_id=84335360-9ee9-4660-bd81-5fe030705672&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=606201630792306&_p_rfs=1&rank_req_id=84335360-9ee9-4660-bd81-5fe030705672&viewability=0.87&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=b2Ta6GoV3qr0dCp_eGp5FQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606201630792306&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601102591845303&adg_ctx=a-8647e86d~t-ikj1&_x_ns_adx_req_id=84335360-9ee9-4660-bd81-5fe030705672&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=601102591845303&_p_rfs=1&rank_req_id=84335360-9ee9-4660-bd81-5fe030705672&viewability=0.87&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=b2Ta6GoV3qr0dCp_eGp5FQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601102591845303&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100555388977&adg_ctx=a-23631a4e~t-ikj1&_x_ns_adx_req_id=84335360-9ee9-4660-bd81-5fe030705672&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005187&_x_ads_sub_channel=other&_x_ns_goods_id=601100555388977&_p_rfs=1&rank_req_id=84335360-9ee9-4660-bd81-5fe030705672&viewability=0.87&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=b2Ta6GoV3qr0dCp_eGp5FQ&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100555388977&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)

gnutls_openpgp_privkey_t key
: the structure that contains the OpenPGP secret key.

unsigned int idx
: the subkey index

gnutls_openpgp_keyid_t keyid
: the buffer to save the keyid.

## Description

Get the key-id for the subkey.

## Returns

the 64-bit keyID of the OpenPGP key.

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