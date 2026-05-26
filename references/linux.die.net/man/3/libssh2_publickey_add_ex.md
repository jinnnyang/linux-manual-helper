---
title: libssh2_publickey_add_ex(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/libssh2_publickey_add_ex"
---

# libssh2_publickey_add_ex(3) - Linux man page

## Name

libssh2_publickey_add_ex - Add a public key entry

## Synopsis

#include <libssh2.h>

int libssh2_publickey_add_ex(LIBSSH2_PUBLICKEY *pkey, const unsigned char *name, unsigned long name_len, const unsigned char *blob,  
unsigned long blob_len, char overwrite,  
unsigned long num_attrs,  
const libssh2_publickey_attribute attrs[])

## Description

TBD

## Return Value

Returns 0 on success, negative on failure.

## Errors

LIBSSH2_ERROR_BAD_USE LIBSSH2_ERROR_ALLOC, LIBSSH2_ERROR_EAGAIN LIBSSH2_ERROR_SOCKET_SEND, LIBSSH2_ERROR_SOCKET_TIMEOUT, LIBSSH2_ERROR_PUBLICKEY_PROTOCOL,

## See Also

## Referenced By

**[libssh2_publickey_add](https://linux.die.net/man/3/libssh2_publickey_add)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENwxqby1dIcpuk4gnlJjRyA&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=604732651367334&adg_ctx=a-c5b09583~t-ikiz&_x_ns_adx_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005182&_x_ads_sub_channel=other&_x_ns_goods_id=604732651367334&_p_rfs=1&rank_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=OElXDLadBzlFEd8Ez4ApoA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=604732651367334&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=604732651367334&adg_ctx=a-c5b09583~t-ikiz&_x_ns_adx_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005182&_x_ads_sub_channel=other&_x_ns_goods_id=604732651367334&_p_rfs=1&rank_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=OElXDLadBzlFEd8Ez4ApoA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=604732651367334&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104337965128&adg_ctx=a-01ec1291~t-ikiz&_x_ns_adx_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005182&_x_ads_sub_channel=other&_x_ns_goods_id=601104337965128&_p_rfs=1&rank_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=OElXDLadBzlFEd8Ez4ApoA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104337965128&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099589571877&adg_ctx=a-e3c25f29~t-ikiz&_x_ns_adx_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005182&_x_ads_sub_channel=other&_x_ns_goods_id=601099589571877&_p_rfs=1&rank_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=OElXDLadBzlFEd8Ez4ApoA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099589571877&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103704808217&adg_ctx=a-ac5fd50e~t-ikiz&_x_ns_adx_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005182&_x_ads_sub_channel=other&_x_ns_goods_id=601103704808217&_p_rfs=1&rank_req_id=c710bfb2-d0e1-495f-a201-4e8a2dc71db4&viewability=0.85&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=OElXDLadBzlFEd8Ez4ApoA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103704808217&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQV-e_0fQL3i09DyqiO9YXtuZecd2BnNTqgfY00PP-8XjYfzUbIq2Hlh_PgphtIdp7n1aeK2XRQGBn00rW_vSjTGBTUKQ)