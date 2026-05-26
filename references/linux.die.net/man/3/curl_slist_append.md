---
title: "curl_slist_append(3): add string to slist - Linux man pageTemu"
source: "https://linux.die.net/man/3/curl_slist_append"
---

# curl_slist_append(3) - Linux man page

## Name

curl_slist_append - add a string to an slist

## Synopsis

**#include <curl/curl.h>**

**struct curl_slist *curl_slist_append(struct curl_slist *** *list,* **const char *** *string* **);**

## Description

curl_slist_append() appends a specified string to a linked list of strings. The existing *list* should be passed as the first argument while the new list is returned from this function. The specified *string* has been appended when this function returns. curl_slist_append() copies the string.

The list should be freed again (after usage) with ****[curl_slist_free_all](https://linux.die.net/man/3/curl_slist_free_all)** (3)** .

## Return Value

A null pointer is returned if anything went wrong, otherwise the new list pointer is returned.

## Example

```
CURL handle;
 struct curl_slist *slist=NULL;

slist = curl_slist_append(slist, "pragma:");
 curl_easy_setopt(handle, CURLOPT_HTTPHEADER, slist);

curl_easy_perform(handle);

curl_slist_free_all(slist); /* free the list again */
```

## See Also

**[curl_slist_free_all](https://linux.die.net/man/3/curl_slist_free_all)** (3),

## Referenced By

**[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDtuSx2LbfaVCObi0QFUCd8&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104693627302&adg_ctx=a-2e21c89b~t-ikj7&_x_ns_adx_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601104693627302&_p_rfs=1&rank_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=uw1J1i9dfV4PdHwPB_9mUw&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104693627302&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104693627302&adg_ctx=a-2e21c89b~t-ikj7&_x_ns_adx_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601104693627302&_p_rfs=1&rank_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=uw1J1i9dfV4PdHwPB_9mUw&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104693627302&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099537734673&adg_ctx=a-0b96a069~t-ikj7&_x_ns_adx_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601099537734673&_p_rfs=1&rank_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=uw1J1i9dfV4PdHwPB_9mUw&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099537734673&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103460257775&adg_ctx=a-f171caec~t-ikj7&_x_ns_adx_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601103460257775&_p_rfs=1&rank_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=uw1J1i9dfV4PdHwPB_9mUw&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103460257775&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103109152816&adg_ctx=a-85530b91~t-ikj7&_x_ns_adx_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601103109152816&_p_rfs=1&rank_req_id=809c5a61-983b-4bd5-8d4c-0e2287d85a4a&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=uw1J1i9dfV4PdHwPB_9mUw&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103109152816&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSjeJvuze2vc6XH9x07D0N2BUVc0X4v6856KKLf-sXdr6jFOQnxas8sSknBxyTL9K-D6-QHwB1n3sFTh0KHUULfciHPrA)