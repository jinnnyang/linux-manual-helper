---
title: "lsdiff(1): which files are modified by patch - Linux man page"
source: "https://linux.die.net/man/1/lsdiff"
---

# lsdiff(1) - Linux man page

## Name

lsdiff - show which files are modified by a patch

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwutRMsUBatrpKYL3_tMP45SquASe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCYCv0v4q_gz6oAwHIA8sEqgTUAU_QA7lSm0BeYSj-GDsIeRzBviUWy-CGRPNq29zxGQJO4809XWaagWAYYZuzAShyvyRNX8BHpYA3KVAtEO8XkI7CNjm9DWqXBTSgLsXilb_vSpYsJ6knNLHRJB1qoa1_wterAJBbwHRipbtCzA1V1hlF2W3xL-EhiZfZE6yu84vCTdIg50dGcgCLdW7IWPXAN5OsuH-ILURBO6xtqnFse7H0i3yq1fm_zGyY_usH_06Ukga2v789v58JQDlV6zebDobAlBqIAnzD9d-qc4ptZxgXMCPSwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYrdT-mZixlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMI48-CmpixlAMVgrt_BB1jigpH8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE&num=1&cid=CAQS0gEABaugfcBrMhw6CACkTDIzde36eOw6cg0M7Hf42jYHN9Wn47j9CvEWfTG46fYsyZcJnRanD5ZM9Zg_FOOVGloXSx7QvKjqqloI-qftNEt0_JuURDL3KwxOabryYLoZJdTz1fmfeyD2rFaPwGmJWX9FmvywYnPJsSqIeoPUNOTLdml9adm6l48gwead34GHXSwvvFZHA9tYk4j7J7ZCygNqDRWCksHBPVfutZkfPOF3szUk8wvsBwiQnOqD7-szfOMoBkdaDN124sE-PsFq_ZM9hWUYAQ&sig=AOD64_2IUhJ11FnPq4hVYF-NoMH348u24w&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI2sqCmpixlAMVgrt_BB1jigpHEAEYASAAEgIPjvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXpv6tuLGGVGy-C9-LOs277GRKvJVTtHxpNk5IO1L3TTui1jQqTzVf4tJS8AJLG8vqEyIfzHks0uSY8utrA-X6seCRK9eKqzFdcOgwJRRlITxaCMfDh5-hwY6gwLIFSXNu4ui2bfeshnaGyXKnx8TRhbZLV4htFl7aRJaQ2Q2O6nPf0-OR0MHvDi-_cfcT40PItIUSNgQXvPIKX6w0RfGW55xEeE_quFWtMSLS0CT19tC3-VXzYlbIsZGtsVs_2p8Yzw25AaNVNK6d4LOXIWVxavnHisSS9KlapukMsVxpjR_16v620yAbsEnNTU2jstVoxqr7qmjPnmL5GvOvDaM-OgMLXJojJSeZ2gMflRyHvMpsE6SebdQyV-9Lpt7lngXQG84nh0jXnTfeGQBk5YNmQdtykbCNQfbbdNE4FddVLTSlNf92nba_bf7YKmNp2XER2UEDcb4vwGz9VlB9_hT-Kjy-MlopKQCO7hyiOwh_-rYmQ8DBlAx6lvgvdf--zu27Pxce7sipYVQPqLqYcSFhGzeAGFylZBwl4q1QpfOge2CaKXNq4LJkwi4eDjhcG9jDq3UNIT20MsgqrbfJ8yaNnrt_N18VTiXiHEfarMSiD5PO7ZILkVscPrvtIWbqMKduhaDL6Ddw6ZyO4WVR9fRrRtUP5tQ7e3NDzXFvQViHqU1tCreUjAr475BLUtnXmHdE16TWRtVkrcvlY4dPO0PG-Duwc-019LSeqDhinRPwsdcLPXugKw0RvExXqhCW0MlFXXiCkDwtwP63WOlL5JUuQX-bNyAKMHl7buSmui6GB90oIBPwL6V_RnQa-uYDoP7LFikPM_bfRJQ3cAoLVA_MiCnxnCIXK2dMsC1E24sBWAJ7lICsx_3ZGXEdZOwGjN-n4a0WsclGKRh3QeIEO0wB2K5x0n29ZeUR9hCtlmUYw_nBsf3MyoL9jDcqUg9c9AxBpBg2sGYjApGqIeZYVCBL_K4twIpOZ_yVAfZ9-3RnB3Nim02q3vSH3Ktq-_4xTvFakz7D88Z1WCzG5mHBsO3f26RAhkLn5eKQU_VXuNJJMtDAVijCUFKZcERfP_ZPbPG5iyQIzpS1Ja8MgvOv_Bczm0mEWXHJQxXwh47JIgbvwArdZJ29MFoHKu2rlsueoKzztiblK9VSmDGeU75j3NoSEV9hDeJ1c7rPOrK-JXh_a3qy5YbEi45fN3PAuba1nk4MzL6U8qw2NzwAyLzuoyrR5t8HFCl6WeBHWRsHzOawm0MKAZeJB2skpYUmFUv1mzrP5McflP0DY-ZZfUAiDmjMylTVj01xU-tOsy3gmiAj_lxrC9B3V7P3NpNByYkDv8Fe2sG6DREluXWvqQPhZlmK60vCapRPOFdL74i43M44rKgrd3dGDdoEXXD7FzzxVNQdk21kHOPZ8D-59IQpMguCVIgasIIO3q1qZZwX3gysLksbvEVjNWv1vOb9LZEeW7HjS4Eo82lmUw-SLo8yVNm5--Gr0KFI6NbFip2B_R8lbjEHKu5rJX7s4Zpi25uc8-TkYbv22M8rES50xOi-0Tms3EaYBY1pCPTAYg69wgTdZ8Y3JLFmJYcCHD49TmRxWarD5MPqao5VDl0orypGZ-cL9lpUaL6nw6TMKWN14dw-w9JrzBOT7AfJCg9LNWN6lMJ0m2ppGn4WW59FTRmaYgyuOlE5cf7K133fL3pL1ke316NljnzX4Z0z6Fm6vXR1a3oAivaGv-i_4JlyDEDc3xfSh6pv7uzFWMap5OsBvp3-FV2s0Sw3C0EFHaq1Fk-svAwMPm7kroMLzYvOqMv5ZSdoHZ_eoHo4XTHSdrjv4Hwqq3R-00rb3ZxrG0fb6XeBfYCVPkUDbdFzPhVLaq81pONRpRYUFFIdfC_ffsEJsxfErx-amALEMyuPH-VZ004_M537lnXEh875KkbGZsHa0wm8wiMB7MwZZtrmBHe4gDyqhJ9WLKH_8XKpD-QTLT2lDPHg2vV-kzt3tX1SrM0Xgekw9u6cXD2afU2QFsZdfGjUQdkrL5pXW9eTVUFUtVdj1T9PXB5F97VPi67lH_wiCnCPK8dGkpK1HyZeeukqwbxAE9T3ZbXwUZpa4GUxvibHxp9bZe4TpSNtrxcu20sMkCmi2FKqTFIcHjJ65w-or30Gy3uHduXd6kDEm3zN7vKzi_A6l-5oSkWEvXC22y_4LUdcnXBh-yUQsCNMJ6ZT29PP3ewq1g8uBXJNzp1nJ6tGN-EyquKOHewuUFDCsM7KnOGCgxx2AgLE7Ou-sSVcyDzT0qp3lNb5lVFnr5ODXCMnWsB7RcOmVF2hOXgUD8ziqO7yDu0Kep5cYQC1aDhbwaqHf_X3pI7-J1eGSFLNxPEAO8NqO_L7gcyjVG2cH6c1mezeBnwhGXH8&opi=122715837)

**lsdiff** [[-n] | [--line-number]] [[-p *n* ] | [--strip-match= *n* ]] [--strip= *n* ] [--addprefix= *PREFIX* ] [[-s] | [--status]] [[-E] | [--empty-files-as-removed]] [[-i *PATTERN* ] | [--include= *PATTERN* ]] [[-x *PATTERN* ] | [--exclude= *PATTERN* ]] [[-z] | [--decompress]] [[-# *RANGE* ] | [--hunks= *RANGE* ]] [--lines= *RANGE* ] [--files= *RANGE* ] [[-H] | [--with-filename]] [[-h] | [--no-filename]] [[-v] | [--verbose]...] [ *file* ...]

**lsdiff** {[--help] | [--version] | [--filter ...] | [--grep ...]}

## Description

List the files modified by a patch.

You can use both unified and context format diffs with this program.

## Options

**-n** , **--line-number**

: 
  Display the line number that each patch begins at. If verbose output is requested (using **-nv** ), each hunk of each patch is listed as well.
  
  For each file that is modified, a line is generated containing the line number of the beginning of the patch, followed by a Tab character, followed by the name of the file that is modified. If **-v** is given once, following each of these lines will be one line for each hunk, consisting of a Tab character, the line number that the hunk begins at, another Tab character, the string "Hunk #", and the hunk number (starting at 1).
  
  If the **-v** is given twice in conjunction with **-n** (i.e. **-nvv** ), the format is slightly different: hunk-level descriptive text is shown after each hunk number, and the **--number-files** option is enabled.

**--number-files**
: File numbers are listed, beginning at 1, before each filename.

**-#** *RANGE* , **--hunks** = *RANGE*
: Only list hunks within the specified *RANGE* . Hunks are numbered from 1, and the range is a comma-separated list of numbers or "first-last" spans; either the first or the last in the span may be omitted to indicate no limit in that direction.

**--lines** = *RANGE*
: Only list hunks that contain lines from the original file that lie within the specified *RANGE* . Lines are numbered from 1, and the range is a comma-separated list of numbers or "first-last" spans; either the first or the last in the span may be omitted to indicate no limit in that direction.

**--files** = *RANGE*
: Only list files indicated by the specified *RANGE* . Files are numbered from 1 in the order they appear in the patch input, and the range is a comma-separated list of numbers or "first-last" spans; either the first or the last in the span may be omitted to indicate no limit in that direction.

**-p** *n* , **--strip-match=** *n*
: When matching, ignore the first *n* components of the pathname.

**--strip** = *n*
: Remove the first *n* components of the pathname before displaying it.

**--addprefix** = *PREFIX*
: Prefix the pathname with *PREFIX* before displaying it.

**-s** , **--status**
: Show file additions, modifications and removals. A file addition is indicated by a "+", a removal by a "-", and a modification by a "!".

**-E** , **--empty-files-as-removed**
: Treat empty files as absent for the purpose of displaying file additions, modifications and removals.

**-i** *PATTERN* , **--include=** *PATTERN*
: Include only files matching *PATTERN* .

**-x** *PATTERN* , **--exclude=** *PATTERN*
: Exclude files matching *PATTERN* .

**-z** , **--decompress**
: Decompress files with extensions .gz and .bz2.

**-H** , **--with-filename**
: Print the name of the patch file containing each patch.

**-h** , **--no-filename**
: Suppress the name of the patch file containing each patch.

**-v** , **--verbose**
: Verbose output.

**--help**
: Display a short usage message.

**--version**
: Display the version number of lsdiff.

**--filter**
: Behave like **[filterdiff](https://linux.die.net/man/1/filterdiff)** (1) instead.

**--grep**
: Behave like **[grepdiff](https://linux.die.net/man/1/grepdiff)** (1) instead.

## See Also

**[filterdiff](https://linux.die.net/man/1/filterdiff)** (1), **[grepdiff](https://linux.die.net/man/1/grepdiff)** (1)

## Examples

To sort the order of touched files in a patch, you can use:

: 
  ```
  lsdiff patch | sort -u | \
    xargs -rn1 filterdiff patch -i
  ```

To show only added files in a patch:
: 
  ```
  lsdiff -s patch | grep '^+' | \
    cut -c2- | xargs -rn1 filterdiff patch -i
  ```

To show the headers of all file hunks:
: 
  ```
  lsdiff -n patch | (while read n file
    do sed -ne "$n,$(($n+1))p" patch
  done)
  ```

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Package maintainer

## Referenced By

**[splitdiff](https://linux.die.net/man/1/splitdiff)** (1)