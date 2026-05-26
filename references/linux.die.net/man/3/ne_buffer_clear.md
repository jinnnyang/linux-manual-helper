---
title: ne_buffer_clear(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/ne_buffer_clear"
---

# ne_buffer_clear(3) - Linux man page

## Name

ne_buffer_clear, ne_buffer_grow, ne_buffer_altered - general purpose of group of functions

## Synopsis

```
#include <ne_string.h>
```

**void ne_buffer_clear(ne_buffer *** *buf* **);**
**void ne_buffer_altered(ne_buffer *** *buf* **);**
**void ne_buffer_grow(ne_buffer *** *buf* **, size_t** *size* **);**

## Description

The **ne_buffer_clear** function sets the string stored in *buf* to be the empty string ("").

The **ne_buffer_altered** function must be used after the string stored in the buffer *buf* is modified by directly rather than using ne_buffer_append, ne_buffer_zappend or ne_buffer_concat.

The **ne_buffer_grow** function ensures that at least *size* bytes are allocated for the string; this can be used if a large amount of data is going to be appended to the buffer and may result in more efficient memory allocation.

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO1-nbNaj548mqc3FF-8OlI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101341813815&adg_ctx=a-441be2b4~t-ikid&_x_ns_adx_req_id=330699b1-376e-46c9-ab89-3726696cef4d&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005184&_x_ads_sub_channel=other&_x_ns_goods_id=601101341813815&_p_rfs=1&rank_req_id=330699b1-376e-46c9-ab89-3726696cef4d&viewability=0.78&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=suR-J6R1ilq6YQOWsEYONA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101341813815&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101341813815&adg_ctx=a-441be2b4~t-ikid&_x_ns_adx_req_id=330699b1-376e-46c9-ab89-3726696cef4d&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005184&_x_ads_sub_channel=other&_x_ns_goods_id=601101341813815&_p_rfs=1&rank_req_id=330699b1-376e-46c9-ab89-3726696cef4d&viewability=0.78&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=suR-J6R1ilq6YQOWsEYONA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101341813815&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104131322290&adg_ctx=a-b20686cf~t-ikid&_x_ns_adx_req_id=330699b1-376e-46c9-ab89-3726696cef4d&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005184&_x_ads_sub_channel=other&_x_ns_goods_id=601104131322290&_p_rfs=1&rank_req_id=330699b1-376e-46c9-ab89-3726696cef4d&viewability=0.78&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=suR-J6R1ilq6YQOWsEYONA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104131322290&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104043484654&adg_ctx=a-7e50d891~t-ikid&_x_ns_adx_req_id=330699b1-376e-46c9-ab89-3726696cef4d&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005184&_x_ads_sub_channel=other&_x_ns_goods_id=601104043484654&_p_rfs=1&rank_req_id=330699b1-376e-46c9-ab89-3726696cef4d&viewability=0.78&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=suR-J6R1ilq6YQOWsEYONA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104043484654&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/transfer/36b46b1b/a9feffa7-974c-4a4e-bde0-c084bf6a704a.png?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605484002184978&adg_ctx=a-7cdb45db~t-ikid&_x_ns_adx_req_id=330699b1-376e-46c9-ab89-3726696cef4d&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005184&_x_ads_sub_channel=other&_x_ns_goods_id=605484002184978&_p_rfs=1&rank_req_id=330699b1-376e-46c9-ab89-3726696cef4d&viewability=0.78&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=suR-J6R1ilq6YQOWsEYONA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605484002184978&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQMvUy14YxxIZ8c7X6V8f5MlNkWT9ZyupNvF562ipFnIzfwqa3n6j59YPzDLwGvmJJmYNxsbYv7x1zbbMYd6E8pm-QSuA)