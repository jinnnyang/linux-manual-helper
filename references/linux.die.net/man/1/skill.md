---
title: "skill(1): send signal/report process status - Linux man pageTemu"
source: "https://linux.die.net/man/1/skill"
---

# skill(1) - Linux man page

## Name

skill, snice - send a signal or report process status

## Synopsis

```
skill [signal to send] [options] process selection criteria
snice [new priority] [options] process selection criteria
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBmeum6BZHPBOm6mYCcOHEk&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj9&_x_ns_adx_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&viewability=0.77&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=ME7VX20CA26hC6xReYAM6A&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601100676705681&adg_ctx=a-35498198~t-ikj9&_x_ns_adx_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601100676705681&_p_rfs=1&rank_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&viewability=0.77&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=ME7VX20CA26hC6xReYAM6A&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601100676705681&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105460310867&adg_ctx=a-c6c0aa8c~t-ikj9&_x_ns_adx_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601105460310867&_p_rfs=1&rank_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&viewability=0.77&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=ME7VX20CA26hC6xReYAM6A&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105460310867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601102591845303&adg_ctx=a-8647e86d~t-ikj9&_x_ns_adx_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=601102591845303&_p_rfs=1&rank_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&viewability=0.77&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=ME7VX20CA26hC6xReYAM6A&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601102591845303&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606201630792306&adg_ctx=a-122c1d6a~t-ikj9&_x_ns_adx_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000037&_x_ads_sub_channel=other&_x_ns_goods_id=606201630792306&_p_rfs=1&rank_req_id=c71b6bab-a460-4363-9923-a3b9d478a73e&viewability=0.77&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=ME7VX20CA26hC6xReYAM6A&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606201630792306&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)

These tools are probably obsolete and unportable. The command syntax is poorly defined. Consider using the killall, pkill, and pgrep commands instead.

The default signal for skill is TERM. Use -l or -L to list available signals. Particularly useful signals include HUP, INT, KILL, STOP, CONT, and 0. Alternate signals may be specified in three ways: -9 -SIGKILL -KILL.

The default priority for snice is +4. (snice +4 ...) Priority numbers range from +20 (slowest) to -20 (fastest). Negative priority numbers are restricted to administrative users.

## General Options

## Process Selection Options

Selection criteria can be: terminal, user, pid, command. The options below may be used to ensure correct interpretation. Do not blame Albert for this interesting interface.

## Signals

The signals listed below may be available for use with skill. When known, numbers and default behavior are shown.

## Examples

## See Also

**[killall](https://linux.die.net/man/1/killall)** (1) **[pkill](https://linux.die.net/man/1/pkill)** (1) **[kill](https://linux.die.net/man/1/kill)** (1) **[renice](https://linux.die.net/man/1/renice)** (1) **[nice](https://linux.die.net/man/1/nice)** (1) **[signal](https://linux.die.net/man/7/signal)** (7) **[kill](https://linux.die.net/man/2/kill)** (2)

## Standards

No standards apply.

## Author

Albert Cahalan <[albert@users.sf.net](mailto:albert@users.sf.net)> wrote skill and snice in 1999 as a replacement for a non-free version, and is the current maintainer of the procps collection. Please send bug reports to <[procps-feedback@lists.sf.net](mailto:procps-feedback@lists.sf.net)>.

## Referenced By

**[pgrep](https://linux.die.net/man/1/pgrep)** (1)