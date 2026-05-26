---
title: "nodeset(1): compute advanced nodeset operations - Linux man page"
source: "https://linux.die.net/man/1/nodeset"
---

# nodeset(1) - Linux man page

## Name

nodeset - compute advanced nodeset operations

## Synopsis

nodeset [COMMAND] [OPTIONS] [nodeset1 [-ixX] nodeset2|...]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Csn2eT9wBaqnHM57p_tMPzZPpgQKe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCmGEvBiK_gz6oAwHIA8sEqgTjAU_QB010E9D3_2adXDN2wEnegPKFqG6ZUk4LltrCkuerDZOaFJP8aWHtlbdSh2pXf7NJ4ZStm8U6MefSSoFUFQMn4OBhypH6uMKi-HLyV6-PE2MHmDuNOxP5um3cTdEQJDqGED-XYLRefjyvjc6TumAdpF2n6JrCmQ2ocpYnidS_ueMaPcY8SOmGttTXBGlpK4RF3Q73GoKUz2PazgiaNu-iqzcXqsQDtCEQ1IUEUrdut6w16aB1vF7cmXv4ZybThv2rr4LRJofeQL9jFG9Hq5yr3zULbWACnx_0bzLMKTp3tF6SwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYm7TBn66xlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIybDFn66xlAMVnrR_BB3NSTog8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAMBF9EASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE&num=1&cid=CAQS0QEABaugff2b8HzlFEs1DQqfFr4MElEqzUj7-vy2CHq5az1TRVKug0hresqU2YSnOmj23KqRTHv5JwX_qWGiTYKEa0B5KnTnmTfWxJmO-9xTEUKeiVL9Vty2W-RdtqtUKTLJr2cY6nnS-cqsPKTBRQLkgTcK0Qse9OK1zWqEZOg046OXlFkCWKA0-K0lSgRreLPBr_7dsYWerxglqb4cJ9I2QTdAtRnbjnThQ_ypCqox_xyaXaOkVaOPuQuJuYzs4AqAg5WmSEt32hNYrXKIzikS7xgB&sig=AOD64_0hcDYxMc4vGQJaAEI0O4Gnn75w2g&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI6arFn66xlAMVnrR_BB3NSTogEAEYASAAEgIiFPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWbFNiCRyud_Sqz5XbMpM2OXjENYMv5-k03O4c0rFvJtMwIty2Y-DTYTixZS_wKxj_NJiFDX_Vt8G7lILcGOaLNxisHnCOAW4Hjq7eS0H-vHR-1rpPYxzjIfx41fTAKoqgxCwm3bs_fCGFVoMLNGSVeJQqxWANdD-5lG0y8Ld-66GPOqVFQaa_AbZVB7bfYFSF3wQp66Lh-ka__3JTEszeA5TUj5GYvOpzjOCDe6gTnbsX0lXm7Xw8UPjc3L246X2UMMai7AC_QDO0QT6GlRLW04R4DqBikCFFQ95TX7Y-P1oxpGf7SsHFCwEZ5VydDvA8OPN7EpmmhaXK2wo_SMjUP9bWO1uiL_P5KeTtCCTQQby6ZVRYciFmWWaaK47N94KM7OgbGAYfP9iGG1w6BNZnd5_QZWLSxZAcegUYb3udhaGO9GS1UWJRubpbdDzvWz209J4JQPn1A7MLM1_f2qL8d-jKVZ3FafhT9bfWxrUb2QrJtIYxwjX2kxXGtcdpcgx2zyQpL2XSf_fbzHkq6lWBZ_cfVtGagucQnsCIYUUS2hB3GRaXTBtBZmYEXGIUI4NBLHhyrR6Q4AQS9ygyAn3hawic0ht_48AWE1JkjwcVjWnzVcI2pmYmYa88_TaxDG6-iVHRYL3GhWYdiEsIr9a8FydjAwfYWXiYYgmrbhC6uBsciw4AeTVew6eWpd_cReVG9JFxDDCYIY8mevBnB-I4vsg6yWqSXmgFf1Y4ts4vzN44iNXqvEhHadNRdznOnXbrGyIh1HrF7LFquxz5x55EYc0JhT_B_HoM_vngosoWq1Y7YShMih6LQWLSkp1ytKEhBbt6sur4YmVknjNwAyPykjyaAgqdQNERdP8iB7udKpKU-TJS5yfXLt7pIDqtAMl5CXU9_h6LLzsU-VPHFiOMxWKtZ5_h_CZ9s6CLa9Ea3Zn42ost7TPQPRY0MIsDN9MjediZaQfwvrnt8GbU9JKg3VdML8qyiuUou6x61kfwxrehV0ipvWDkD9IW7pi1U1Z8lC1UkqzGnVa-dZ5fz8hAyn_ZCYkrfMxyMjzkzVijv8qQzRKHqocFXLJS9_r0D3xFDed59_oRxT_aKsiVxfBLNQshXLXS_cAm5v1XwtmGE3kVtwxyoawCiajVFVNSdc30U2Gpp_FjHKgjF4YlJOWnA4MU2e9z_uTlX9QCvtvEC1Y90ZEnzpYHS9lEwnRwhZ0iseGpLheihu8xsoIJZjnyoyAMqxEcJIj2sArZhaJHxRLdlq7TUUfppOmMRwnhZnrJA-8p3LwsxYgRNISc3_TNsSQUq-lJZ2IUWX479XT6LXB0taN7zoI2THxSOl803m13qYfp3aA-Al9bXbABk_c2Vli7PZ41NioEFQi1RPKfpYMQbZ3ox2HmdSKaTpjMSDp-d8tYt5hva7GhBJCAzIDTjcoFkFM8vz3Iyw4EJpyoXCklNaCoTXKVxwIDBBHwkBkduD2syXH1klNXUAj0-pFKlYIyDK-JO2iffa61Ff-BxF4ZF6Qo_S731n7NwuPk8mn6VFtMx9NDjJloWQkDMihf-PqyDkwdoUJyo_xn7j_5CJZDT0PiV6kMXLe1oH7pRqdxOpJ7V7mOR11TdX-DT3zZLmIJs_s_ityYho8SNHLHQvgfhoI4Tz2WfyGz3bq6IPwlzJru6eVJTsicv5sXRsudym18jTOQkZGjr27JIqnwtes7ehppeqMTaAKaBbfC9CK0HeHVY9lgPLA3OJJCEvl6cjW3AscZOBtrnLqMPn58ogl52gBHWSkHkml3PqKj7MVLKSn21Uq9w8CLw2AluLbG2MSoTm1NuV707amFGM6ku_p_NqvBuHtBWVs4T4xsrZ83uq6X4pLq8db831u4xcoZJtcsV3wAwpBSh3mJjE5KcZn3ww3R6fnPPiQwBZ0_VUdmbJ-LSzaSmeeNpTpokcIyOSZEmIH44WCNll-_94H8oDvGB6Frezbem9Fhy1CeTGTQCp-gGFESbRHFwEsBWqQHZLOAHKdZ-9d0XYcfOm80hVSzzmUcknQdWyCy8MwiOHgeHccEH4NMYCvGwosa-TNJ3ST9x3RsVZiRxGnq2N9N7mOYx8bMvm2TBMhGQm90YKidJtP8Ai-DbsMI-3gostWv1eRfDbYGEhV0f9ZEaghiZB7frItyiQi_ZA7nr14aOvrj3rCJIvtspu8uZhfvyHNyuoTGUF9DuiOI6PO3XIsrFyl1tooGFTSNdmh_R8NQuoqg94w3W5YHi9jjcgc65taJ-sm6CxEKRvNQhZVyYFLQtdkq0hAtr8U6DAMs1BUic4ecHqAm15MpcQXFfn8K5JPsfo5L92phz7mU7GwuiC9HzcD_Ly0XW9T3crfsaLKEmJZY-nv4mKsaK1ogHARsFuG3F5fQXuW4-Zm_K3_UC4UY_ajqtAKlRphiK&opi=122715837)

nodeset is an utility command provided with the ClusterShell library which implements some features of ClusterShell's NodeSet and RangeSet Python classes. It provides easy manipulation of indexed cluster nodes and node groups. It is automatically bound to the library node group resolution mechanism. Thus, nodeset is especially useful to enhance cluster aware administration shell scripts.

## Options

**--version**

: show program's version number and exit
: **-h, --help**
: show this help message and exit
: **-s** *GROUPSOURCE,* **--groupsource=** *GROUPSOURCE*
: optional groups.conf(5) group source to use
: **Commands:**
: **-c, --count**

show number of nodes in **nodeset** (s)

: **-e, --expand**

expand **nodeset** (s) to separate nodes (see also -S *SEPARATOR* )

: **-f, --fold**

fold **nodeset** (s) (or separate nodes) into one nodeset

: **-l, --list**

list node groups, list node groups and nodes (-ll) or list node groups, nodes and node count (-lll). When no argument is specified at all, this command will list all node group names found in selected group source (see also -s *GROUPSOURCE* ). If any nodesets are specified as argument, this command will find node groups these nodes belongs to (individually). Optionally for each group, the fraction of these nodes being member of the group may be displayed (with -ll), and also member count/total group node count (with -lll). If a single hyphen-minus (-) is given as a nodeset, it will be read from standard input.

: **-r, --regroup**

fold nodes using node groups (see -s *GROUPSOURCE* )

: **--groupsources**

list all configured group sources (see groups.conf(5))

: **Operations:**
: **-x** *SUB_NODES,* **--exclude=** *SUB_NODES*

exclude specified nodeset

: **-i** *AND_NODES,* **--intersection=** *AND_NODES*

calculate nodesets intersection

: **-X** *XOR_NODES,* **--xor=** *XOR_NODES*

calculate symmetric difference between nodesets

: **Options:**
: **-a, --all**

call external node groups support to display all nodes

: **--autostep=** *AUTOSTEP*

auto step threshold number when folding nodesets, if not specified, auto step is disabled. Example: autostep=4, "node2 node4 node6" folds in node[2,4,6] but autostep=3, "node2 node4 node6" folds in node[2-6/2]

: **-d, --debug**

output more messages for debugging purpose

: **-q, --quiet**

be quiet, print essential output only

: **-R, --rangeset**

switch to RangeSet instead of NodeSet. Useful when working on numerical cluster ranges, eg. 1,5,18-31

: **-G, --groupbase**

hide group source prefix (always *@groupname* )

: **-S** *SEPARATOR,* **--separator=** *SEPARATOR*

separator string to use when expanding nodesets (default: ' ')

: **-I** *SLICE_RANGESET,* **--slice=** *SLICE_RANGESET*

return sliced off result; examples of SLICE_RANGESET are "0" for simple index selection, or "1-9/2,16" for complex rangeset selection

: **--split=** *MAXSPLIT*

split result into a number of subsets

: **--contiguous**

split result into contiguous subsets (ie. for nodeset, subsets will contain nodes with same pattern name and a contiguous range of indexes, like foobar[1-100]; for rangeset, subsets with consists in contiguous index ranges)"""

For a short explanation of these options, see -h, --help.

If a single hyphen-minus (-) is given as a nodeset, it will be read from standard input.

## Extended Patterns

The nodeset command benefits from ClusterShell NodeSet basic arithmetic addition. This feature extends recognized string patterns by supporting operators matching all Operations seen previously. String patterns are read from left to right, by proceeding any character operators accordinately.

**Supported character operators**
: ,
: indicates that the *union* of both left and right nodeset should be computed before continuing
: !
: indicates the *difference* operation
: &
: indicates the *intersection* operation
: ^
: indicates the *symmetric difference* (XOR) operation
: Care should be taken to escape these characters as needed when the shell does not interpret them literally.

**Examples of use of extended patterns**
: **$ nodeset -f node[0-7],node[8-10]**
: 
  ```
  node[0-10]
  ```
: **$ nodeset -f node[0-10]!node[8-10]**
: 
  ```
  node[0-7]
  ```
: **$ nodeset -f node[0-10]&node[5-13]**
: 
  ```
  node[5-10]
  ```
: **$ nodeset -f node[0-10]^node[5-13]**
: 
  ```
  node[0-4,11-13]
  ```

**Example of advanced usage**
: **$ nodeset -f @gpu^@slurm:bigmem!@chassis[1-9/2]**
: This computes a folded nodeset containing nodes found in group @gpu and @slurm:bigmem, but not in both, minus the nodes found in odd chassis groups from 1 to 9.

## Exit Status

An exit status of zero indicates success of the nodeset command. A non-zero exit status indicates failure.

## Examples

**Getting the node count**

: **$ nodeset -c node[0-7,32-159]**
: 
  ```
  136
  ```
: **$ nodeset -c node[0-7,32-159] node[160-163]**
: 
  ```
  140
  ```
: **$ nodeset -c @login**
: 
  ```
  4
  ```

**Folding nodesets**
: **$ nodeset -f node[0-7,32-159] node[160-163]**
: 
  ```
  node[0-7,32-163]
  ```
: **$ echo node3 node6 node1 node2 node7 node5 | nodeset -f**
: 
  ```
  node[1-3,5-7]
  ```

**Expanding nodesets**
: **$ nodeset -e node[160-163]**
: 
  ```
  node160 node161 node162 node163
  ```

**Excluding nodes from nodeset**
: **$ nodeset -f node[32-159] -x node33**
: 
  ```
  node[32,34-159]
  ```

**Computing nodesets intersection**
: **$ nodeset -f node[32-159] -i node[0-7,20-21,32,156-159]**
: 
  ```
  node[32,156-159]
  ```

**Computing nodesets symmetric difference (xor)**
: **$ nodeset -f node[33-159] --xor node[32-33,156-159]**
: 
  ```
  node[32,34-155]
  ```

**Splitting nodes into several nodesets (expanding results)**
: **$ nodeset -e --split=3 node[1-9]**
: 
  ```
  node1 node2 node3
  node4 node5 node6
  node7 node8 node9
  ```

**Splitting non-contiguous nodesets (folding results)**
: **$ nodeset -f --contiguous node2 node3 node4 node8 node9**
: 
  ```
  node[2-4]
  node[8-9]
  ```

## History

Command syntax has been changed since nodeset command available with ClusterShell v1.1. Operations, like *--intersection* or *-x* , are now specified between nodesets in the command line.

**ClusterShell v1.1:**
: **$ nodeset -f -x node[3,5-6,9] node[1-9]**
: 
  ```
  node[1-2,4,7-8]
  ```

**ClusterShell v1.2+:**
: **$ nodeset -f node[1-9] -x node[3,5-6,9]**
: 
  ```
  node[1-2,4,7-8]
  ```

## See Also

clush(1), clubak(1), groups.conf(5).

## Bug Reports

**Use the following URL to submit a bug report or feedback:**

: [https://github.com/cea-hpc/clustershell/issues](https://github.com/cea-hpc/clustershell/issues)

## Author

Stephane Thiell, CEA DAM <[stephane.thiell@cea.fr](mailto:stephane.thiell@cea.fr)>

## Copyright

CeCILL-C V1

## Referenced By

**[clush.conf](https://linux.die.net/man/5/clush.conf)** (5)