---
title: explain_truncate_or_die(3) - Linux man pageTemu
source: "https://linux.die.net/man/3/explain_truncate_or_die"
---

# explain_truncate_or_die(3) - Linux man page

## Name

explain_truncate_or_die - truncate a file and report errors

## Synopsis

#include <libexplain/truncate.h>  
void explain_truncate_or_die(const char *pathname, long long length);

## Description

The **explain_truncate_or_die** function is used to call the **[truncate](https://linux.die.net/man/2/truncate)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_truncate](https://linux.die.net/man/3/explain_truncate)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_truncate_or_die(pathname, length);
  ```

*pathname*
: The pathname, exactly as to be passed to the **[truncate](https://linux.die.net/man/2/truncate)** (2) system call.

*length*

The length, exactly as to be passed to the **[truncate](https://linux.die.net/man/2/truncate)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[truncate](https://linux.die.net/man/2/truncate)** (2)

: truncate a file to a specified length

**[explain_truncate](https://linux.die.net/man/3/explain_truncate)** (3)
: explain **[truncate](https://linux.die.net/man/2/truncate)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJXL4QTmff3oM53LZ_kPg8I&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj4&_x_ns_adx_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005181&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&viewability=0.2&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=eaXrMUbjb6frXuVYnYOygQ&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj4&_x_ns_adx_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005181&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&viewability=0.2&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=eaXrMUbjb6frXuVYnYOygQ&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099657924495&adg_ctx=a-de470724~t-ikj4&_x_ns_adx_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005181&_x_ads_sub_channel=other&_x_ns_goods_id=601099657924495&_p_rfs=1&rank_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&viewability=0.2&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=eaXrMUbjb6frXuVYnYOygQ&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099657924495&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=605908297953055&adg_ctx=a-4476a6c5~t-ikj4&_x_ns_adx_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005181&_x_ads_sub_channel=other&_x_ns_goods_id=605908297953055&_p_rfs=1&rank_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&viewability=0.2&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=eaXrMUbjb6frXuVYnYOygQ&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=605908297953055&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103704808217&adg_ctx=a-ac5fd50e~t-ikj4&_x_ns_adx_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005181&_x_ads_sub_channel=other&_x_ns_goods_id=601103704808217&_p_rfs=1&rank_req_id=cb5a5b3e-2a8d-47cb-91d8-60d305ad6bf2&viewability=0.2&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=eaXrMUbjb6frXuVYnYOygQ&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103704808217&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTgu8SBWmmQ3D23GNXReXg0qsII2T_P7zEgF5dqntLynj0ELfn9759rf2CXaQK5wxQ-eP9myOJ3IQrJ59y4oa-uILouhQ)