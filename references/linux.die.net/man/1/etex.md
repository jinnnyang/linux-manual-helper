---
title: "etex(1): extended TeX - Linux man page"
source: "https://linux.die.net/man/1/etex"
---

# etex(1) - Linux man page

## Name

etex, einitex, evirtex - extended TeX

## Synopsis

**etex** [ *options* ] [ **&** *format* ] [ *file* | **\** *commands* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CRA-XL5kBaqClPO2ytdEP3PaN6QSe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCNeHEoSzAgz6oAwHIA8sEqgTgAU_QShV0VQYhguV0M3n5dTCZJeD9TppqZuJhgn9sDLGFLZRAW05b_DAa9vHWLJBScu_HWFXmJz93W-VZwGIeJdm4Q9SFx3abnnQTQ-olx0kaxXwOSydVrVtrqNMTVrXk0I798qzMTMC2tlKrSR03_eP50bkJ-3TVuAqg4YDht-K1dDKmJyslWafjwZgc6q9YLgJwyGAgXCeGxB2CTQhmq-4vfDiwjMLI8J3DjLWucqdNYOmpHv3aaBiy0ASPxKipkf9zvhaopAnlpX9xCm9gX_onphJ6jed92wN2h0zjtULVwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYtebNne6wlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIkYXSne6wlAMVbVktBB1ceyNN8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE&num=1&cid=CAQS0gEABaugfTB74EAw_I3Npw42LIkGcz0NOWkqsvaeY3QZm6EuM9gqdo8T5mTngwBStugDGve4qXUT6j57qvID8k5zpXAv61giBSq1lLI91rdW4UIc30xuP_Qu0dcYae2wJpnE1hKuzhnL3BvUHW2gx48xwl6fTKzPSFHr7TXxGogqFOFX4fcvMDzyJxThUGAa8vV4vYCLLpFNFPkfWa6wDb1IMUW-vCxh2i3UsxTXE-N4JNB95f9MHAkBXG2HVugSuGZfUovyR2WKxixgE7-drVTTDokYAQ&sig=AOD64_1EAJNdJjEzN7R6RTgO89NWvITPSA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI4PjRne6wlAMVbVktBB1ceyNNEAEYASAAEgLQYPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWdhELZxMFGXFfrs1IYIKVAfCR0zT317bUUdMis0u95iVjM342EAl28o0mak_UoHQ9RPH8nR_fhqD5zVD2PWKBbum36ebUETJXbrBo_VuPLf8gVXy8uoraDBgHS2nAX8_wMMGP9Zw_vSKMnuGcvMXaN0YdcBKTC7RmJQ9gjzBzq8vbLFayAThLB2L4gg1yOdoDWsvnFekJ7Tf4PYFXRL1MR6aTmv9cu3EHHWnmc874A6CpbIWohgtYWVuZvY02noGrD64Pux9UcZfUjVTGOCH7AU9IIGT3bHIr7aAoqZpl9KSoUtKQ3Dly9QNClLWf7f6EGDTXAbtE5uEkmozZzGlw2xhNNJF-MA5eOHVsxt6f-UqNmcrTqFJSSEas2kxVp0pu-pW0AhYThwJcpd78MSZHR66IL8CXPNthhCWOef5FwXaS94IeHAMoSxXMcWLD2QOS3x_L2zQd1eivwM1kJTVzld8OdL7D8JTzAtZ_PvqqipNCOCBMzrxPcWX5jj1BXFMA0pg24wLskIbGRHstJNpDd1CPe40jP-Q94OWA0phvumb9alpSIsMqbrSZR1sqcyFW5gG773A_C9cIIZTR4FXm-hOgLjAoOOjo8Qmio9hNYiaEYUTI9TK3D-WmR-qUPP8rv0EH4lPL1QiULC5fBhdOL4DiYWG2UWhsc4uyYYZp8uNs_55mhlqMMc0Xfw0wryP2tOcqPin-0bZqbHLf2EIGz3bKwpNj1Xy0lc3XqHgx0NlCJNqr0OJv7yrXBH5dEQICV5Zy9whAfwToDNePAudzL-VfxN1AhPd8N9LC759t9zd1LBA16zVk1YJPDRhc5L8E9Hf6v_BIKp7LWMd_tHdB2kiI9bxhdwsdSct3ZX4B-VIojptR-pL1nYgEFBh5DyO85A3-3onBqwxE3gy_zr0jAbU9fdkcZ32EPLMmMKeA7p_HHuJBpdVxSmpPzsMm5_PpPL3znNe4Gr3Z4dLtJ3JaWls9u4x8Q7ik5v27Ksjs5vVFr29zSFI2iIwtUOH2-Mnw5b27T_XFNH_ndu8gso9ko5N5sGWpNh8QjwxObR9mID2k0i_wdifBWNITkaQlG0h9Nsg4rWRTZhXSfBFcpb-8BVQdWpRRKgtFF7WMV-hawJoxhkyKucwt8WK01Mf8VNEWjFjzITmPM3tOQ-dteiiFROIuQTrAWShRo9zTM8768HjkDp-52XIcM9XUvo90zce3oY1cGZmP2DLYmjV8C7NW0kGcPwdIcLvTGydFCREb5gOXQkEy90LZT0pOqAo9xc7h-9xZsMnjW5MhmvmfD_Ufloqajvun3aew60ta-G8xpqSZBP4zWJ4yyNGZQjH1BJ0zt6u4zCxFSg0msTIJ0O0_NuD6_iGp--OShr2yo25f1Gs9ICguwD9-ydUa5gbL2mJin67xi10Uegy5j1PA1OB3VwaLwMkgq0bjTAfUTVcjLOMmFh9fhk5GIKMti20bwQsS0GAHL5W-B1VSDVXGaAHwBWCij7zzHmV3bEO610rQbabJ6hvktPLVX8n5Dz6raG0r-3OiGxRRc6181eryQxn27-19u-9kfV54rG3EJSEHAhsP-qGZZiF-ZmsB1erit1NZ6PgaOt-pK2bZEBa5buvCdwxtm8vKELS6D3UWb7GRmECqK2Ksu5ua9uK00OACXlQrZ6N3JWg9tRM9upCHLJ2OqI6Jd2DJFDnbzuFGBNmpG4PS1d7qMOfkqGsXd2VA0amFDbM0PKDxW0uAqDZqEeSW5YNI2f7-yb62emyQIWg4hJLkkbt3r_yVtHqvXoeELaf1p5hKSFzDHQ-tk3s906MbTt24OY-VXwrEFvtr82kozHVqNEmdBWk8N2waJwJV7LW_jgTkqDWrTJQmZbpkBZvJiEskKzX0tpArTwTin23S1hAKfLsynaf8naGVMbaGgDSm55iEPmmIN896rBhzyjjAxSudwmA5SmGUau1uXH1-FfAgEt4DxJ6n22eFfXe4mlDM4atJ8z0AgXQpq7LPGzsfBbAcxjZaM89Z9uaBI9DVBNv0o0xhg9L4IPfdYLgFoZMR7jn4wXc14kB6ebYy06KkJ0pI27UBQruJLGXsvK8FcpoEin2s4mDv7wbd-Wit10RzEqGY-HWkx0egE3hdZiDJw52OzMa27MOhlMydkPsiEaxs51NWe8IfWLVi8vCzh0IPEjl8u_BKdmYPekKAuTshKbFxyEILybJ47jr6BpOj3I4QhgJX3JOSXCEnu4omSniKEeMlBd017U2kwRmIVMz-Tf5taHs2gsL8ofkFJlNLLflRBAFJ_FU1PMe-T6jM_CloUXrqG55yEy0F8PSlpMCO4VR95eNT6O6NLwTr9Cix6q0KZdsi5Px2oXwAFRLqNZgrHh02UHkR19xrXPj5UQcLKk0artLMHT8B4Wly0x1xhDM-XlOM0&opi=122715837)

Run the e-TeX typesetter on *file* , usually creating *file.dvi* . If the file argument has no extension, ".tex" will be appended to it. Instead of a filename, a set of e-TeX commands can be given, the first of which must start with a backslash. With a **&** *format* argument e-TeX uses a different set of precompiled commands, contained in *format.fmt* ; it is usually better to use the **-fmt** *format* option instead.

e-TeX is the first concrete result of an international research & development project, the NTS Project, which was established under the aegis of DANTE e.V. during 1992. The aims of the project are to perpetuate and develop the spirit and philosophy of TeX, whilst respecting Knuth's wish that TeX should remain frozen.

e-TeX can be used in two different modes: in *compatibility mode* it is supposed to be completely interchangable with standard TeX. In *extended mode* several new primitives are added that facilitate (among other things) bidirectional typesetting.

An extended mode format is generated by prefixing the name of the source file for the format with an asterisk (*). Such formats are often prefixed with an 'e', hence **etex** as the extended version of **tex** and **elatex** as the extended version of **latex** . However, **eplain** is an exception to this rule.

The **einitex** and **evirtex** commands are e-TeX's analogues to the **initex** and **virtex** commands. In this installation, they are symbolic links to the **etex** executable. These symbolic links may not exist at all.

e-TeX's handling of its command-line arguments is similar to that of the other TeX programs in the *web2c* implementation.

## Options

This version of e-TeX understands the following command line options.

**-fmt** *format*
: Use *format* as the name of the format to be used, instead of the name by which e-TeX was called or a *%&* line.

**-enc**

Enable the encTeX extensions. This option is only effective in combination with **-ini** . For documentation of the encTeX extensions see **[http://www.olsak.net/enctex.html](http://www.olsak.net/enctex.html)** .

**-etex**

Enable the e-TeX extensions. This option is only effective in combination with **-ini** .
**-file-line-error**
: Print error messages in the form *file:line:error* which is similar to the way many compilers format them.

**-no-file-line-error**
: Disable printing error messages in the *file:line:error* style.

**-file-line-error-style**
: This is the old name of the **-file-line-error** option.

**-halt-on-error**
: Exit with an error code when an error is encountered during processing.

**-help**

Print help message and exit.

**-ini**

Start in *INI* mode, which is used to dump formats. The *INI* mode can be used for typesetting, but no format is preloaded, and basic initializations like setting catcodes may be required.
**-interaction** *mode*
: Sets the interaction mode. The mode can be either *batchmode* , *nonstopmode* , *scrollmode* , and *errorstopmode* . The meaning of these modes is the same as that of the corresponding \commands.

**-ipc**

Send DVI output to a socket as well as the usual output file. Whether this option is available is the choice of the installer.
**-ipc-start**
: As **-ipc** , and starts the server at the other end as well. Whether this option is available is the choice of the installer.

**-jobname** *name*
: Use *name* for the job name, instead of deriving it from the name of the input file.

**-kpathsea-debug** *bitmask*
: Sets path searching debugging flags according to the bitmask. See the *Kpathsea* manual for details.

**-mktex** *fmt*
: Enable mktex *fmt* , where *fmt* must be either *tex* or *tfm* .

**-mltex**

Enable MLTeX extensions. Only effective in combination with **-ini** .
**-no-mktex** *fmt*
: Disable mktex *fmt* , where *fmt* must be either *tex* or *tfm* .

**-output-comment** *string*
: Use *string* for the *DVI* file comment instead of the date.

**-output-directory** *directory*
: *directory* instead of the current directory. Look up input files in *directory* first, the along the normal search path.

**-parse-first-line**
: If the first line of the main input file begins with *%&* parse it to look for a dump name or a **-translate-file** option.

**-no-parse-first-line**
: Disable parsing of the first line of the main input file.

**-progname** *name*
: Pretend to be program *name* . This affects both the format used and the search paths.

**-recorder**
: Enable the filename recorder. This leaves a trace of the files opened for input and output in a file with extension *.fls* .

**-shell-escape**
: Enable the **\write18{** *command* **}** construct. The *command* can be any shell command. This construct is normally disallowed for security reasons.

**-no-shell-escape**
: Disable the **\write18{** *command* **}** construct, even if it is enabled in the *texmf.cnf* file.

**-src-specials**
: Insert source specials into the *DVI* file.

**-src-specials** *where*
: Insert source specials in certain placed of the *DVI* file. *where* is a comma-separated value list: *cr* , *display* , *hbox* , *math* , *par* , *parent* , or *vbox* .

**-translate-file** *tcxname*
: Use the *tcxname* translation table to set the mapping of input characters and re-mapping of output characters.

**-default-translate-file** *tcxname*
: Like **-translate-file** except that a *%&* line can overrule this setting.

**-version**
: Print version information and exit.

## Environment

See the Kpathsearch library documentation (the 'Path specifications' node) for precise details of how the environment variables are used. The **kpsewhich** utility can be used to query the values of the variables.

One caveat: In most e-TeX formats, you cannot use ~ in a filename you give directly to e-TeX, because ~ is an active character, and hence is expanded, not taken as part of the filename. Other programs, such as Metafont, do not have this problem.

TEXMFOUTPUT
: Normally, e-TeX puts its output files in the current directory. If any output file cannot be opened there, it tries to open it in the directory specified in the environment variable TEXMFOUTPUT. There is no default value for that variable. For example, if you say *etex paper* and the current directory is not writable, if TEXMFOUTPUT has the value */tmp* , e-TeX attempts to create */tmp/paper.log* (and */tmp/paper.dvi* , if any output is produced.)

TEXINPUTS
: Search path for *\input* and *\openin* files. This should probably start with ''.'', so that user files are found before system files. An empty path component will be replaced with the paths defined in the *texmf.cnf* file. For example, set TEXINPUTS to ".:/home/usr/tex:" to prepend the current direcory and ''/home/user/tex'' to the standard search path.

TEXFORMATS
: Search path for format files.

TEXPOOL
: search path for **etex** internal strings.

TEXEDIT
: Command template for switching to editor. The default, usually **vi** , is set when e-TeX is compiled.

TFMFONTS
: Search path for font metric ( *.tfm* ) files.

## Files

The location of the files mentioned below varies from system to system. Use the **kpsewhich** utility to find their locations.

*etex.pool*
: Text file containing e-TeX's internal strings.

*texfonts.map*
: Filename mapping definitions.

**.tfm*

Metric files for e-TeX's fonts.

**.fmt*

Predigested e-TeX format (.fmt) files.

## Notes

Starting with version 1.40, pdfTeX incorporates the e-TeX extensions, so in this installation eTeX is just a symbolic link to pdfTeX. See **[pdftex](https://linux.die.net/man/1/pdftex)** (1). This manual page is not meant to be exhaustive. The complete documentation for this version of e-TeX can be found in the info manual *Web2C: A TeX implementation* .

## Bugs

This version of e-TeX implements a number of optional extensions. In fact, many of these extensions conflict to a greater or lesser extent with the definition of e-TeX. When such extensions are enabled, the banner printed when e-TeX starts is changed to print **e-TeXk** instead of **e-TeX** .

This version of e-TeX fails to trap arithmetic overflow when dimensions are added or subtracted. Cases where this occurs are rare, but when it does the generated *DVI* file will be invalid.

## See Also

**[pdftex](https://linux.die.net/man/1/pdftex)** (1), **[tex](https://linux.die.net/man/1/tex)** (1), **[mf](https://linux.die.net/man/1/mf)** (1).

## Authors

e-TeX was developed by Peter Breitenlohner (and the NTS team).

TeX was designed by Donald E. Knuth, who implemented it using his system for Pascal programs. It was ported to Unix at Stanford by Howard Trickey, and at Cornell by Pavel Curtis. The version now offered with the Unix TeX distribution is that generated by the to C system ( **web2c** ), originally written by Tomas Rokicki and Tim Morgan.

The encTeX extensions were written by Petr Olsak.

## Referenced By

**[fmtutil.cnf](https://linux.die.net/man/5/fmtutil.cnf)** (5), **[pdfetex](https://linux.die.net/man/1/pdfetex)** (1), **[pdfxtex](https://linux.die.net/man/1/pdfxtex)** (1)