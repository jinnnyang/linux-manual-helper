---
title: "inncheck(8): check inn config/database files - Linux man pageTemu"
source: "https://linux.die.net/man/8/inncheck"
---

# inncheck(8) - Linux man page

## Name

inncheck - check inn configuration and database files.

## Synopsis

**inncheck** [ **-a** ] [ **-v** ] [ **-pedantic** ] [ **-f** ] [ **-perm** ] [ **-noperm** ] [ **file=value | file** ]

## Description

*Inncheck* examines various configuration files and databases and verifies things about them. Things verified depend on the file being checked, but generally are things like permissions, ownership, syntax errors in config files, etc.

*Inncheck* does not make changes to any files -- it just reports what it thinks may be wrong, and it is up to the operator to fix the problem.

The set of files checked may be restricted by using **file** or **file=value** arguments. For example, putting **incoming.conf** causes only the *incoming.conf* file to be checked. Using **incoming.conf=/tmp/incoming.conf** on the command line will cause *inncheck* to only verify the incoming.conf file, and it will perform the checks on the file /tmp/incoming.conf file instead of the default one.

Valid values for *file* are:

> ```
> active
> control.ctl
> expire.ctl
> incoming.conf
> inn.conf
> moderators
> newsfeeds
> overview.fmt
> nntpsend.ctl
> passwd.nntp
> readers.conf
> ```

## Options

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHFfoBvEa4yrpmciNyxehrI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606058823142727&adg_ctx=a-2993a6ab~t-ikiz&_x_ns_adx_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000032&_x_ads_sub_channel=other&_x_ns_goods_id=606058823142727&_p_rfs=1&rank_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&viewability=0.86&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=iUsluCsKTLwFtGOppe7v2Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606058823142727&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606058823142727&adg_ctx=a-2993a6ab~t-ikiz&_x_ns_adx_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000032&_x_ads_sub_channel=other&_x_ns_goods_id=606058823142727&_p_rfs=1&rank_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&viewability=0.86&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=iUsluCsKTLwFtGOppe7v2Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606058823142727&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105460310867&adg_ctx=a-c6c0aa8c~t-ikiz&_x_ns_adx_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000032&_x_ads_sub_channel=other&_x_ns_goods_id=601105460310867&_p_rfs=1&rank_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&viewability=0.86&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=iUsluCsKTLwFtGOppe7v2Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105460310867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601099520001728&adg_ctx=a-feb261f1~t-ikiz&_x_ns_adx_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000032&_x_ads_sub_channel=other&_x_ns_goods_id=601099520001728&_p_rfs=1&rank_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&viewability=0.86&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=iUsluCsKTLwFtGOppe7v2Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601099520001728&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104442083155&adg_ctx=a-35290d84~t-ikiz&_x_ns_adx_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117687052000032&_x_ads_sub_channel=other&_x_ns_goods_id=601104442083155&_p_rfs=1&rank_req_id=85cbb3e2-a845-438c-b040-c14b682613d6&viewability=0.86&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=iUsluCsKTLwFtGOppe7v2Q&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104442083155&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSSvQ2DTBeCEuI1540GZHmlPAYXv54zLcZY2Rl7zy3sIPcXIltUmvhICyDZ6jlEh7RtzqpJG6_IbSwmTcIqEakeJcnOWw)

**-a**
: If any '' **file** '' value or '' **file=value** '' pairs (see below) are given, then normally only the files they refer to are checked. Use the '' **-a** '' flag to specify that *all* files should be checked regardless. In this case the form **file=value** will be the more useful.

**-v**
: Use the '' **-v** '' option to get more verbose output.

**-pedantic**
: Use the '' **-pedantic** '' option to get reports on things that are not necessarily wrong, but may indicate a bad configuration -- such as *inn.conf* missing a key.

**-f**
: Use the '' **-f** '' flag to have inncheck print the appropriate chown/chgrp/chmod command necessary to fix a problem that it reports. Any other output lines will be prefixed with a ''#'' character to make the output be valid input for a shell. Note that the '' **-perm** '' flag must be used as well when using this flag.

**-perm**
: Inncheck checks all files for permission problems. If the '' **-perm** '' flag is used, then *only* the files specified by the **file** or **file=value** command line arguments will be checked for problems other than permission problems.

**-noperm**
: To avoid doing any checking of file permissions or ownership, use the '' **-noperm** '' option.

## Examples

To have *inncheck* check all files for syntax and permission problems simply:

> ```
> inncheck
> ```

To have *inncheck* check all files for permission problems and to verify the syntax of the active and incoming.conf files do:

> ```
> inncheck -perm active incoming.conf
> ```

To fix the permissions problems noted in the output of the above command, modify it as follow:

> ```
> inncheck -f -perm | sh
> ```

To have *inncheck* check the test newsfeeds file in /var/tmp/newsfeeds.testing, do:

> ```
> inncheck newsfeeds=/var/tmp/newsfeeds.testing
> ```

To have *inncheck* check all the files as it normally does, but to specify a different location for the newsfeeds file, so:

> ```
> inncheck -a newsfeeds=/var/tmp/newsfeeds.testing
> ```

## Bugs

If the '' **-f** '' and '' **-perm** '' options are used together, along with '' **-a** '' or some '' **file** '' or '' **file=value** '' arguments that refer to a file with a syntax problem, then the output will no longer be valid input for a shell.

## History

Written by Brendan Kehoe <[brendan@cygnus.com](mailto:brendan@cygnus.com)> and Rich Salz <[rsalz@uunet.uu.net](mailto:rsalz@uunet.uu.net)> This is revision 5909, dated 2002-12-03.

## See Also

***[active](https://linux.die.net/man/5/active)** (5)* , ***[expire.ctl](https://linux.die.net/man/5/expire.ctl)** (5)* , ***[history](https://linux.die.net/man/5/history)** (5)* , ***[incoming.conf](https://linux.die.net/man/5/incoming.conf)** (5)* , ***[inn.conf](https://linux.die.net/man/5/inn.conf)** (5)* , ***[newsfeeds](https://linux.die.net/man/5/newsfeeds)** (5)*