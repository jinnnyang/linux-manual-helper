---
title: xauth_selinux(8) - Linux man pageTemuTemu
source: "https://linux.die.net/man/8/xauth_selinux"
---

# xauth_selinux(8) - Linux man page

## Name

xauth_selinux - Security Enhanced Linux Policy for the xauth processes

## Description

Security-Enhanced Linux secures the xauth processes via flexible mandatory access control.

The xauth processes execute with the xauth_t SELinux type. You can check if you have these processes running by executing the **ps** command with the **-Z** qualifier.

For example:

**ps -eZ | grep xauth_t**

## Entrypoints

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHFfoBvEa4yrpmciNyxehrI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105589452626&adg_ctx=a-ab10aa3e~t-ikiz&_x_ns_adx_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601105589452626&_p_rfs=1&rank_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=BG_8hRiE7Y_cMmk3bysBng&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105589452626&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105589452626&adg_ctx=a-ab10aa3e~t-ikiz&_x_ns_adx_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601105589452626&_p_rfs=1&rank_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=BG_8hRiE7Y_cMmk3bysBng&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105589452626&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101341813815&adg_ctx=a-441be2b4~t-ikiz&_x_ns_adx_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601101341813815&_p_rfs=1&rank_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=BG_8hRiE7Y_cMmk3bysBng&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101341813815&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=606201630792306&adg_ctx=a-122c1d6a~t-ikiz&_x_ns_adx_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=606201630792306&_p_rfs=1&rank_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=BG_8hRiE7Y_cMmk3bysBng&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=606201630792306&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/fancy/f68c29e0-546f-47aa-9ea2-e213f1676f10.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f68c29e0-546f-47aa-9ea2-e213f1676f10.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601103534518307&adg_ctx=a-eb4b89fa~t-ikiz&_x_ns_adx_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005186&_x_ads_sub_channel=other&_x_ns_goods_id=601103534518307&_p_rfs=1&rank_req_id=ff48edca-f9eb-4efd-ba20-eabc86900f24&viewability=0.84&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=BG_8hRiE7Y_cMmk3bysBng&ads_w=336&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601103534518307&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQbfl6O8CaSYgB8Ev_ermy53ZUsU2-JXTLksNEdRAF0p5ZVBdM9cn41cZknoSp2YGQkxsNRe5CZtaAl1HhXJ2BRg0EPKw)

The xauth_t SELinux type can be entered via the "xauth_exec_t" file type. The default entrypoint paths for the xauth_t domain are the following:"

/usr/bin/xauth, /usr/X11R6/bin/xauth

## Process Types

SELinux defines process types (domains) for each process running on the system

You can see the context of a process using the **-Z** option to **ps**

Policy governs the access confined processes have to files. SELinux xauth policy is very flexible allowing users to setup their xauth processes in as secure a method as possible.

The following process types are defined for xauth:

**xauth_t**

Note: **semanage permissive -a xauth_t**

can be used to make the process type xauth_t permissive. Permissive process types are not denied access by SELinux. AVC messages will still be generated.

## File Contexts

SELinux requires files to have an extended attribute to define the file type.

You can see the context of a file using the **-Z** option to **ls**

Policy governs the access confined processes have to these files. SELinux xauth policy is very flexible allowing users to setup their xauth processes in as secure a method as possible.

The following file types are defined for xauth:

**xauth_exec_t**

- Set files with the xauth_exec_t type, if you want to transition an executable to the xauth_t domain.

**xauth_home_t**

- Set files with the xauth_home_t type, if you want to store xauth files in the users home directory.

**xauth_tmp_t**

- Set files with the xauth_tmp_t type, if you want to store xauth temporary files in the /tmp directories.

Note: File context can be temporarily modified with the chcon command. If you want to permanently change the file context you need to use the **semanage fcontext** command. This will modify the SELinux labeling database. You will need to use **restorecon** to apply the labels.

## Managed Files

The SELinux process type xauth_t can manage files labeled with the following file types. The paths listed are the default paths for these file types. Note the processes UID still need to have DAC permissions.

**initrc_tmp_t**

**mnt_t**

/mnt(/[^/]*)

/mnt(/[^/]*)?

/rhev(/[^/]*)?

/media(/[^/]*)

/media(/[^/]*)?

/etc/rhgb(/.*)?

/media/.hal-.*

/net

/afs

/misc

/rhev

**nfs_t**

**tmp_t**

/tmp

/usr/tmp

/var/tmp

/var/tmp/vi.recover

**user_home_t**

/home/[^/]*/.+

**user_tmp_t**

/tmp/gconfd-.*

**xauth_home_t**

/root/.Xauth.*

/root/.xauth.*

/root/.serverauth.*

/var/lib/pqsql/.xauth.*

/var/lib/pqsql/.Xauthority.*

/var/lib/nxserver/home/.xauth.*

/var/lib/nxserver/home/.Xauthority.*

/home/[^/]*/.xauth.*

/home/[^/]*/.Xauthority.*

/home/[^/]*/.serverauth.*

**xauth_tmp_t**

**xdm_tmp_t**

/tmp/.X11-unix(/.*)?

/tmp/.ICE-unix(/.*)?

/tmp/.X0-lock

**xdm_var_run_t**

/usr/ **lib** (64)?/qt-.*/etc/settings(/.*)?

/var/run/[gx]dm.pid

/etc/kde3?/kdm/backgroundrc

/var/run/kdm(/.*)?

/var/run/gdm(/.*)?

/var/run/slim.*

/var/run/lxdm(/*.)?

/var/run/slim(/.*)?

/var/run/xauth(/.*)?

/var/run/xdmctl(/.*)?

/var/run/lxdm.pid

/var/run/lxdm.auth

/var/run/gdm_socket

## Commands

**semanage fcontext** can also be used to manipulate default file context mappings.

**semanage permissive** can also be used to manipulate whether or not a process type is permissive.

**semanage module** can also be used to enable/disable/install/remove policy modules.

**system-config-selinux** is a GUI tool available to customize SELinux policy settings.

## Author

This manual page was auto-generated using **sepolicy manpage** by mgrepl.

## See Also

**[selinux](https://linux.die.net/man/8/selinux)** (8), **xauth** (8), **[semanage](https://linux.die.net/man/8/semanage)** (8), **[restorecon](https://linux.die.net/man/8/restorecon)** (8), **[chcon](https://linux.die.net/man/1/chcon)** (1), **sepolicy** (8)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">  Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEHFfoBvEa4yrpmciNyxehrI&pixel=true) [](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikiz&_x_ns_adx_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005183&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&viewability=0.16&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=tsJBlwlH9lWhOUxKgapstA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101665671864&adg_ctx=a-8e6c862b~t-ikiz&_x_ns_adx_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005183&_x_ads_sub_channel=other&_x_ns_goods_id=601101665671864&_p_rfs=1&rank_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&viewability=0.16&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=tsJBlwlH9lWhOUxKgapstA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101665671864&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601105626486867&adg_ctx=a-738f8313~t-ikiz&_x_ns_adx_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005183&_x_ads_sub_channel=other&_x_ns_goods_id=601105626486867&_p_rfs=1&rank_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&viewability=0.16&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=tsJBlwlH9lWhOUxKgapstA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601105626486867&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601101341813815&adg_ctx=a-441be2b4~t-ikiz&_x_ns_adx_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005183&_x_ads_sub_channel=other&_x_ns_goods_id=601101341813815&_p_rfs=1&rank_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&viewability=0.16&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=tsJBlwlH9lWhOUxKgapstA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601101341813815&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280) [![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)](https://www.temu.com/ul/kuiper/un1.html?subj=feed-un&_bg_fs=1&_p_mat1_type=1&_p_jump_id=725&_x_vst_scene=adg&goods_id=601104043484654&adg_ctx=a-7e50d891~t-ikiz&_x_ns_adx_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&conn_type=CONNECTION_UNKNOWN&_x_ads_creative_id=4117774496005183&_x_ads_sub_channel=other&_x_ns_goods_id=601104043484654&_p_rfs=1&rank_req_id=1d28e92d-f56b-4ad2-8a7a-045a0effa4a0&viewability=0.16&_x_ads_csite=banner_image&_x_ns_rpg_type=1&_x_ads_account=1534098184&_x_ads_set=2117687052000005&_x_ns_adx_auction_id=tsJBlwlH9lWhOUxKgapstA&ads_w=870&_x_ads_id=3117687052000005&plcmt_c1=Computers_Electronics_and_Technology_Programming_and_Developer_Software&_x_ns_gid=601104043484654&locale_override=100~en~JPY&_x_ads_channel=adx_google&_x_ns_adx_p_type=1&placement=die.net&_x_cid=mat_-1&_x_ns_plat=web&ads_h=280)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR6syQkuJasjvMWr4OdsAb5FeSUliijiQV0a2F4nqnUJ0nvRYNPVmapCS9xfxz_1ZCFxfvHfuY7Sj_y6Wez8SY9_cAEIA)