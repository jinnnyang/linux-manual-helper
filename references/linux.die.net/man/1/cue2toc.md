---
title: "cue2toc(1): convert CUE to TOC format - Linux man page"
source: "https://linux.die.net/man/1/cue2toc"
---

# cue2toc(1) - Linux man page

## Name

cue2toc - convert CUE to TOC format

## Synopsis

**cue2toc** [ **-hnqv** ] [ **-o** *tocfile* ] [ **-w** *wavefile* ] [ *cuefile* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C3vYOY44BasPyIbqG_tMPyOyd6AWe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCnSooJVu_gz6oAwHIA8sEqgTjAU_QSloANNZtBw66EX_i0ymy4R3lpBTvArQXCPY-Q-3OURk7NWyrKzmO-NM-gEDLB9_uTwcSbdHY3pahhExCRrpIlrkLvdKhP1PJR4-9UPDEmE3mLBuIlTP0Aj54PiGhxyrZhuC6VOnN0M6Fhn8wjNFQ6e0K_hntFbwfTwBfWbJ3EELkpfH2Ee6PEbmr8ohH8jCO5-LNR1SPXCIdy0V2gmCiON7plbhZuKe-87UBDGHb_xr1xYFNwn6sd0Opg8Mhn2S52_NSMmTxII1zZovf-xtqt157YglyOQ0NYbvgjlg57lApwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYgL629-OwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI_7W69-OwlAMVOoN_BB1Idgdd8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADn-EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE&num=1&cid=CAQS0gEABaugfbLzTvWbUVQUfETHKKPbU05GgON5g4u_CKVsilXYYDD2xNQ-mWcKpDUMYRQAlVyvTfRKh13UVGDU-BmCJkCZhmDkRq4EfV_vPBg_AF5lAoEFgtBYD_seb2OzNCWsbz155eFlM2JW5L6iEMs-9IZdAiruQ3o6OLiX71x8_TcEzShyhnpE5JalbTCf5aMFGFRxVl4hJwx_F1uSXpBjfuO_bI3qFUOQYhBfnTicg4ff9mp6LDcJIUDPa9V4eeJFkWGTNOrwEq9CAN9SayR0U_YYAQ&sig=AOD64_3HHWjLeR7B3u9Yejrlh16Dh2baiw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIg7C69-OwlAMVOoN_BB1IdgddEAEYASAAEgJwUPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWJlP5jJMScm5PpnXkLzX4WJIWmKeC2Kfg0IhMgwoHyK_VrAajFEzh1qaj9nBsOa3sEg2Tz5QpevSD95ws0yx7cgK9iV-is-SwDkbzj2_pujyl7tR0YSo-uINo5rpQuS8IOyqV9uw4IxpgVZ8Hd2BTA6mleLz84L2SePo2jTHbq8AAOQQcCayCQ2zvNNDWkn2DRxWFBE3d6P0nRXrj5RC22gFw58f0jvKxR7KNQZXGgR80kBgIAqqDamrMXWEZZhBxBtndA_gO-kVjU6bdBYzzJF2w4c1bcDtzQQp9J-WnDPFdYpyVmFwZ9jTyl2CYbkO96FXT3RNPSQGxhPspzN1PsjFW465rqHooGWX3SOOTHL7uq32zNLo15GgKkmznpvCDsVjBOkSmIMUnEQ8p79Tk-ETaxlHYfZH3JPKnF3DhFFq0aK9rZFxWCwwPSE7Kj_EC_OagH2-13-9R3q58t_QqXAoZnLBDNwWT2QUtg4NGToWqyuBd6Vgdfz1RM4_cK1CaVgQeqRxnmk_olYu6Bty90TnHXx71d6NWUK7Mrfqce797RwZ3FosQvyIIpPudzdqCVXZy3f578AB1jp2Ns9RK-tykQTKa7T_GRgVsgFVXSe2XDISwWCOatPJ5M-k6rGnRlVDRCJS-S6-7KAFasHQMCAxHtCa3M4fNkJpVoyeL1DTxSxWAL2c9vgk0265MwU6bZW1FHGK-6k_yerjGYrTyByXOZxG08t8R2ll5V8yx48tUUvna8Xhou6pMkwC0B-4ntvsYlieChAy-2ktaB-sIWRfNkH1mzKiEJ9PEig9j34wtwSpdjYb22zIwP4RWqcoW4SYX99L2ZLVvRsp3NIRkWBAyfCec6husnMhze_kI7Nf67PXiiwGOCUZrncyO-Id50WMWLbfJVSZE4gQ1u-EeiPYXZqpzYbSZqI7ikoWD1sv-OpZ_pGGw_fqNltiBiHN9QgLZuBCcULb-fLi6kMTVB5hO2pUWAelL1wxZuLZetPqwxT1NQOgWoP7pfBzY65SwI-4rbbB-gZax8mKh0rZDZSY34WVXVPJLHuS4pCwQdZSuZnDB6Uih3PbSzMBJbDIGLTkdSvQyuWai0eiD6XS3kw-AUYPR1XZmlT39rTZEJW3OvpOkku_zztzm7-T4wZV9TjxM0VSYS3ALoW_EsFJ0fX-tEYHZEFPqSN8PVVbtIyV7PWm7BylguF9O02Ok6cOC_IiKXwhFB7Ud-kWzCT-wgIGdGR_ixh9ymw6Gd3hlIYDSwz6JJ1SomMdQ7MBL1qwBvjdW3cIwmRQ7p4oKf6nHvqESwBTYshWl2CJ00UQVOp3dyufVGc0lJksnDZWv2s31JQuzhXyoOtqF4oOekkbTucmtt0eWLhlBEH1GD4rN2HvYKoR30OXzoos2BPeqJjUw25Mrf7WHaaFflDg596SRKu55io5uJdX0CRq1eO_OwmF61ZO9LXuJu_Zn_kU5qKfmgKFnQob1R7bP2-1en83ybbxv1yDwPBD9XKVfUVhNQJu9TiTZ0OJis9EjSRntlp4yZSGwt8m5ArLhg0vcSVgKOC__GtIquBCmd1qCK5E2Kju5lzLpS1EoXbpLSw6ZUDjm7o4o8UYqc0O4t7jTxTd_mU2v6_X5KzWOYA-HIY4Ip4J4aHLD9S6kbius1TdJuPyp-Elg8PlvXvT5aWahCSqxJ03wGlD3l_aE5uDnbTFnzuiAArGB--u5gkN7qjs8LWzF-6oRkQUTQ_QxuS79OTMPG_-UZ1gtaLl-GdEaplLOU8qtU-odPt2booO6vxq3TSyzddVpexmNGLGmA2KLVG22kwB0phH9uczNZnYLs27ApLfvZx-Hl57F6ATjW9aMrrWNQ_yclRpY-RnGTgSsSpkRs8SGZTqM4Fukr9PfVC5gClqDwHM-nd9tDfkHkFy-VJd5q0b369yxj1v9cBraU341sBN_8MyYdxqWs_fzPfkO0a8rrzvsueo22o38ckek4I7X5mx10YsOZxqU4qU4AGOUnv37c7yWNqT_e2IJKp_xTajb_JnknISEjKCKbH5pGtWB8DmAykqnp61ZSkb7iXht64sTKBmUexZ5S-UMYV8dQISuaBXALChjxuQwuzdEgN_UIsQgp3iiPMfkigD-79dkKRrOIUouoXmqpIJ3FlRnAN-kr2wb_qor26P674F2Vv4baoQxoWCbcTDujCOxHsF4hpvAZh3TszqliDCskkBAS-ocHs7OC_tiklFo4DuBTdnUn_XlCgvAlqCovnPeT90o3wcijRJclGZNFAnol1dLKzL9RKrGWczJX_Byl5-8MrSP6izXVtylAekueQJ-aeuOTsLHgGeHmGCjwFKfw0ycAObjEA7IvvfaGtssJAYst9OahhqjB2_LbXkTWWQzQ9fU6DYAqZPni_jrk3np_4HN90p9XRjk5eSNnWg&opi=122715837)

**Cue2toc** converts *cuefile* from CUE to TOC format and writes the result to *tocfile* . If either *cuefile* or *tocfile* is omitted or a single dash "-" **cue2toc** reads from standard input and writes to standard ouput respectively.

CUE files are text files describing the layout of a CD-Rom and typically carry the extension ".cue".

Cdrdao is a CD-burning application which has its own native TOC format to describe the disc layout. Although cdrdao has direct support for reading CUE files, it is currently limited to data tracks only. So **cue2toc** 's main usefulness lies in converting CUE files containing audio tracks.

Output of CD-Text data can be disabled with the **-n** option.

CUE files often come with MP3 files but since cdrdao doesnt support decoding them on the fly they probably must be decoded by other means prior to writing the CD (e.g. using **lame** ). For this reason you can specify a filename with the **-w** option to be used for all audio tracks instead of the one in the CUE file. Of course this is only really useful if all the tracks are based on the same file. This seems to be the case quite often however.

**Cue2toc** normally displays warning messages for unsupported commands and constructs. The **-q** option disables these warnings.

## Options

**-h**

print a short help message

**-n**

no CD-Text; disable output of CD-Text information
**-o** *tocfile*
: write result to *tocfile* instead of standard ouput

**-q**

quiet mode; do not print warnings

**-v**

print version number
**-w** *wavefile*
: use *wavefile* for all audio tracks

## Cue Format

What follows is a description of the CUE format expected by **cue2toc** . For information about the TOC format please consult the **[cdrdao](https://linux.die.net/man/1/cdrdao)** (1) manual page.

CUE files consist of commands and their arguments which must be separated from each other by any number of whitespace characters. Space, horizontal tabulator, newline and carriage return are recognized as whitespace characters except inside strings surrounded by double quotes, where they are part of the string. Commands are not case sensitive. CD-Text data can be at most 80 characters per item.

Timecode values are accepted in the forms "X:X:X", "X:X" and "X" where each "X" must consist of at most two digits and may be zero padded to the left. They are interpreted as "M:S:F", "S:F" and "F" respectively where "M" means "minutes" and must be in the range 0 <= M <= 99, "S" means "seconds" and must be in the range 0 <= S <= 59, and "F" means "frames" and must be in the range 0 <= F <= 74.

CUE files are logically divided into a global section and one to 99 track sections. Inside these sections the following commands are allowed:

**Global Section**

**REM** *anything_to_newline* **  
CATALOG** *string* **  
CDTEXTFILE** *string* **  
TITLE** *string* **  
PERFORMER** *string* **  
SONGWRITER** *string* **  
FILE** *string* **BINARY** | **MOTOROLA** | **AIFF** | **WAVE** | **MP3**
**REM**

Optional. Introduces a comment. Anything from there on up to and including the next newline character is ignored. Comments can appear anywhere in the file but not between a command and its arguments.
**CATALOG**
: Optional. The Media Catalog Number of the disc. Must be exactly 13 characters.

**CDTEXTFILE**
: Optional. Specifies an external file containing CD-Text data. Ignored.

**TITLE**

Optional. The CD-Text title of the disc.
**PERFORMER**
: Optional. The CD-Text performer of the disc.

**SONGWRITER**
: Optional. The CD-Text songwriter of the disc.

**FILE**

Required. The name and type of the file to be used for all following tracks. The *string* contains the name of the file followed by one of **BINARY** , **MOTOROLA** , **AIFF** , **WAVE** or **MP3** . As far as **cue2toc** is concerned the type of the file is effectively ignored. Nonetheless **MOTOROLA** , **AIFF** and **MP3** cause printing of a warning message since these file types can not be used directly with cdrdao.
The first appearance of a **TRACK** command causes leaving of the global section and entering the track section.

**Track Section**

**TRACK** *number mode* **  
REM** *anything_to_newline* **  
FLAGS** [ **DCP** ] [ **4CH** ] [ **PRE** ] [ **SCMS** ] **  
ISRC** *string* **  
TITLE** *string* **  
PERFORMER** *string* **  
SONGWRITER** *string* **  
PREGAP** *timecode* **  
INDEX** *number timecode* **  
POSTGAP** *timecode* **  
FILE** *string* **BINARY** | **MOTOROLA** | **AIFF** | **WAVE** | **MP3**
**TRACK**

Required. Starts a new track definition. The *number* is ignored. The *mode* must be one of **AUDIO** , **MODE1/2048** , **MODE1/2352** , **MODE2/2336** or **MODE2/2352** .

**FLAGS**

Optional. Defines the flags for this track. Must be followed by one or more of the following commands: **DCP** (digital copy permitted), **4CH** (four channel audio), **PRE** (pre-emphasis enabled) and **SCMS** (serial copy management system). **SCMS** is ignored because there is no corresponding option in the TOC format.

**ISRC**

Optional. The International Standard Recording Code for this track. Must be exactly 12 characters long.

**TITLE**

Optional. The CD-Text title of this track.
**PERFORMER**
: Optional. The CD-Text performer of this track.

**SONWRITER**
: Optional. The CD-Text songwriter of this track.

**PREGAP**

Optional. The length of the track pregap to be filled with zero data. Mutually exclusive with **INDEX 0** .
**POSTGAP**
: Optional. The length of the track postgap to be filled with zero data.

**INDEX**

Optional. The *number* must be in the range 0 <= *number* <= 99. Index number 1 specifies the start of the track. Index number 0 is the start of the track pregap filled with data from the file, i.e. the difference between index 0 and index 1 is the length of the pregap. Index 0 is mutually exclusive with **PREGAP** . Index numbers greater than 1 specify subindexes for this track and must be sequential.

**FILE**

Optional in track section. The syntax is the same as described above and if it appears inside a track specification it takes effect on the next **TRACK** command.

## Limitations

The command **CDTEXTFILE** and the flag **SCMS** have no equivalent in the TOC format and are ignored.

CUE files containing data tracks which specify a starting time greater than zero cannot be converted by **cue2toc** because the TOC format does not provide a way to specify a starting time at all for data tracks. However if the CUE file does not contain any audio tracks you can try to use the CUE file directly with cdrdao.

## Example

Suppose we have the following CUE file "uwe.froehn.cue" describing an audio CD with CD-Text data:

```
REM Example CUE file with audio tracks
 CATALOG 1234567890123
 TITLE "Der Berg ruft"
 PERFORMER "Uwe Froehn"
 FILE "uwe.froehn.mp3" MP3

TRACK 01 AUDIO
   TITLE "Meine Mama ist die Beste"
   PERFORMER "Uwe Froehn"
   SONGWRITER "Hansi Klabuster"
   REM two seconds pregap filled with audio data
   INDEX 00 00:00:00
   INDEX 01 00:02:00
   REM subindexes
   INDEX 02 00:35:17
   INDEX 03 01:12:44

TRACK 02 AUDIO
   TITLE "Hoch oben im Tal"
   SONGWRITER "Gabi Geil"
   REM no pregap
   INDEX 01 02:45:38

TRACK 03 AUDIO
   REM pregap with zero data
   PREGAP 00:4:47
   INDEX 01 07:58:74
   REM postgap with zero data
   POSTGAP 00:35:00
```

Since cdrdao cannot decode the MP3 file on the fly this step must be carried out by hand, e.g. using lame:

```
lame --decode uwe.froehn.mp3 uwe.froehn.wav
```

Although the filename appears only once in the example CUE file it gets written for every track in the TOC file so you would need to edit lots of occurences of the filename in the TOC file by hand. For this reason you can specify a string with the **-w** option to be used by **cue2toc** as the filename for all audio tracks. The command

```
cue2toc -w uwe.froehn.wav -o uwe.froehn.toc uwe.froehn.cue
```

should produce the file uwe.froehn.toc with the following content:

```
CATALOG "1234567890123"
 CD_DA
 CD_TEXT {
     LANGUAGE_MAP {
         0 : EN
     }
     LANGUAGE 0 {
         TITLE "Der Berg ruft"
         PERFORMER "Uwe Froehn"
     }
 }

TRACK AUDIO
     CD_TEXT {
         LANGUAGE 0 {
             TITLE "Meine Mama ist die Beste"
             PERFORMER "Uwe Froehn"
             SONGWRITER "Hansi Klabuster"
         }
     }
     AUDIOFILE "uwe.froehn.wav" 00:00:00 02:45:38
     START 00:02:00
     INDEX 00:35:17
     INDEX 01:12:44

TRACK AUDIO
     CD_TEXT {
         LANGUAGE 0 {
             TITLE "Hoch oben im Tal"
             SONGWRITER "Gabi Geil"
         }
     }
     AUDIOFILE "uwe.froehn.wav" 02:45:38 05:13:36

TRACK AUDIO
     PREGAP 00:04:47
     AUDIOFILE "uwe.froehn.wav" 07:58:74
     SILENCE 00:35:00
```

## See Also

**[cdrdao](https://linux.die.net/man/1/cdrdao)** (1), **[lame](https://linux.die.net/man/1/lame)** (1)

## Bugs

Since **cue2toc** 's definition of the CUE format is entirely based on a number of different CUE files the author came across there is a very high probability that it will not work correctly with all the other CUE files you might encounter. If this is the case for you please send the problematic CUE file along with the version number of **cue2toc** to <[dermatsch@gmx.de](mailto:dermatsch@gmx.de)>.

## Author

Matthias Czapla <[dermatsch@gmx.de](mailto:dermatsch@gmx.de)>