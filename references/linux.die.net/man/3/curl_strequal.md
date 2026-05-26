---
title: curl_strequal(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/curl_strequal"
---

# curl_strequal(3) - Linux man page

## Name

curl_strequal, curl_strnequal - case insensitive string comparisons

## Synopsis

**#include <curl/curl.h>**

**int curl_strequal(char *** *str1* **, char *** *str2* **);**

**int curl_strenqual(char *** *str1* **, char *** *str2* **, size_t** *len* **);**

## Description

The **curl_strequal()** function compares the two strings *str1* and *str2* , ignoring the case of the characters. It returns a non-zero (TRUE) integer if the strings are identical.

The **curl_strnequal()** function is similar, except it only compares the first *len* characters of *str1* .

These functions are provided by libcurl to enable applications to compare strings in a truly portable manner. There are no standard portable case insensitive string comparison functions. These two work on all platforms.

## Availability

These functions will be removed from the public libcurl API in a near future. They will instead be made "available" by source code access only, and then as curlx_strequal() and curlx_strenqual().

## Return Value

Non-zero if the strings are identical. Zero if they're not.

## See Also

***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDtuSx2LbfaVCObi0QFUCd8&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099608233933&adg_ctx=a-a52874fe~t-ikj7&_x_ns_adx_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601099608233933&_p_rfs=1&rank_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&viewability=0.8&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=jl1uIyrDVIonTvF83Av50w&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099608233933&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/765d8db1-bb86-4601-88af-d44fd1b8f222.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/765d8db1-bb86-4601-88af-d44fd1b8f222.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099608233933&adg_ctx=a-a52874fe~t-ikj7&_x_ns_adx_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601099608233933&_p_rfs=1&rank_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&viewability=0.8&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=jl1uIyrDVIonTvF83Av50w&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099608233933&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/28049706-1288-4932-a370-3745da1bf167.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/28049706-1288-4932-a370-3745da1bf167.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099603804793&adg_ctx=a-a2385da1~t-ikj7&_x_ns_adx_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601099603804793&_p_rfs=1&rank_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&viewability=0.8&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=jl1uIyrDVIonTvF83Av50w&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099603804793&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/82243b10-e661-47bc-9dde-63474a605af6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/82243b10-e661-47bc-9dde-63474a605af6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099730726384&adg_ctx=a-f549d96b~t-ikj7&_x_ns_adx_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601099730726384&_p_rfs=1&rank_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&viewability=0.8&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=jl1uIyrDVIonTvF83Av50w&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099730726384&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/a208bcfb6f444578ae2ad080e3b4767a-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a208bcfb6f444578ae2ad080e3b4767a-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105008533396&adg_ctx=a-5135cbb9~t-ikj7&_x_ns_adx_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000038&_x_ads_sub_channel=other&_x_ns_goods_id=601105008533396&_p_rfs=1&rank_req_id=232e3337-3454-46eb-b6dc-f4f34d14e311&viewability=0.8&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=jl1uIyrDVIonTvF83Av50w&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105008533396&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQW2HUX2swlwbtiNYhjvdy4UjUc9LOLgkvA6OIIkGaKJ3Ufuxj33iOAFJiXmLcHf27kgi8B09fj0KWggvCrGFDqFhVSQQ)