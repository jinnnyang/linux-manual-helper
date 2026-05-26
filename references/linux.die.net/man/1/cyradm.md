---
title: cyradm(1) - Linux man page
source: "https://linux.die.net/man/1/cyradm"
---

# cyradm(1) - Linux man page

## Name

cyradm - Cyrus administration shell, alter ego of Cyrus::IMAP::Shell

## Synopsis

```
$ cyradm [--user user] [--[no]rc] [--systemrc file] [--userrc file] \
> [--port n] [--auth mechanism] [--tlskey keyfile] [--notls] \
> [--server] server
```

but possibly

```
$ perl -MCyrus::IMAP::Shell -e 'run("myscript")'
```

or even (not recommended)

```
use Cyrus::IMAP::Admin::Shell;

run('myscriptname');
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼  
云天翼云[天翼云](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[OpenClaw一键  
部署，开箱即用](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[天翼云-安全隔离版OpenClaw部署  
服务,低至8.8元/月](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[查看详情](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CMCQb9o4BarfOMrv20PEPjt3koAGe4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAradCdawv4M-qAMByAPLBKoE3AFP0MKl18Pz48i1Bcvt2K23O0Ihn21sscAHKwygt4QVhW0msS_WaQVOOuZFlPd61dnBD_8xm6Wb_doU9fi1L23BR3wVfU9DPwbaD3AtezNtkWeOwUUi-y-FS8uQJhI0vJ8jz3uEqbNjPXpNvkrfzWuBSkDugEpCE5itvpO2IZzmHP9nQjP2MwFI9i7yOU_YtDxJoO89Z5KidCYep5P2fQsUQSitodWs1pPLhw3RXqrB2i9LZWrApJ6ieS6q003XZe7gtiyDbxyXeN54V7sHEKIxT6aVufBSckETVRbJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-5bTveSwlAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIq6nXveSwlAMVOzs0CB2OLhkU8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAAA-90ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE&num=1&cid=CAQS0gEABaugfXZOCH7GxfAl5LjAwHDNC8bevMqxgwNGFyuzU6vS7T8MB_diphwFarsbDp1k34wncIdx4X5S_H0hrTOFqdjUalAbvyeAngSumd2Tsv9uBpsQI7_yGo71h1TJYfEeAmAtbg3NHdIb9lKNVNlQQAsQGyrPvZHMm2YrFBdta7RngcbJKfVlnMDq2JBY5nDpDxPSr5S2gtq7GmBBYSd1sZHaJvO5pjMvqJko6EZTZR2mBSDLL3sY6tLtNoU5FzRERpkTmnzAU-E6-l3G5zHUEMMYAQ&sig=AOD64_1D0xj1b6EROondKT0xOTqMNUStEQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIt6HXveSwlAMVOzs0CB2OLhkUEAEYASAAEgLqT_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVOumVAEesIwO6jB-2d9YBQIRwz16hs0ANXLZFh9R2DArRQPqbVwV9jNZFAuZ05sedIgfKt3bDpuYuPS3y04hXaA7S11d2SbDuyTCIkZyzYOmZo3uY-ccbBWxk_TThNEF4bNiU76ljsDWgO765QHsQOVpnCItaWMx5aKSwXaXopeI3sRVcCzeu8Ln89HIAEJfyk2F2L08uuzzxCVPHn0QC0laJ1vQLNB1A2uCT5SS9AkN3P6gKKtxdVHi3eAy_f9uXiYzvFC-ISxQllG5IZO-DRvIf8egfwZyE-X6Ly3xlw3Pr6FIYa21SEysHaKV3F1xg-APwmsbGfKH25TyoYf8_Do3BgUrG7r-zJJgb9ioTEaQGCFAmhLL4Cw4BxgPSut-L2EQ4TSeaJ4DZ-gI0EBkCt_gWz2pIomViewTBYSK3pN9ZzDyzZqBuYSK5o-KaqRIbnyN8PYpewcyEnsoXhph8HqMIVnCaegKY0GuTiGfhyIk0vYQf3BmRtGptq5rlNGA7opwc9oAhj3EvIxijpp0cU25NJYnFd_XttPeSkwlJK9okyYcppoELVn5A954Rp8axTfnsQJhk5b2snBdBB5UQHPZzKMdE_Ldp0GCZ41Jw7WMAG1GnjYvoR4lsDCzTCH4z78VCnVOFSx00SeW6bM_lWPk3yU5kqkOCoAbzlBRVc1ahMfYv28rQdXvFjpmXwNN3vN_vXDzw4I-ph9rnsajTC8jjvmcEu5rOTbI4YMlSKen8ScQ511WLl7YpA5yKC45YDLtOEYDKanSuJ_XIiYTmvUYyPww5wWrHY3SevnsF2X5xT4Dyz0UCNvaEjmVqs20P0w711oLJzU4ldPyuc1IGOAMLR1N9-i03GW5BIDaKrdaBlYykYZU4hJDmuosdqP_nWv2yRgv3t6MOJjM2sEC6ajUgnlARUspQKkm9JhN96qWHOqKKL_bKp5RgNGTAeIqrpdRlcJh39DctWnwkq9Gpa-R7Zux2RZLM_qSYCBc6YloiUxBoP5OW6-jk-mudkGvndPyv7dduwuuGMVqZqZ7nP9ljd4P6PCM467FYCwjMlZTcB2_BGlYyDstZNvhBqpRti2dVHBzTbufWG4Gpf2OMPHfrQvOZZzWNxgbRCnPY_eCrGtQcf3V9EM9wpyVnfEgys_Yy-pjf2-PjCn425wAiSFYMFQAUe-_Kt71a2uF3aiTlA8QwOxa_mQSXz4dmKq5f6UqDbMJO-lYNJ9HmEV0nVDLmGQhdBC9ozCwP2RD3vY-LOm4yPs5b_l3tTFpiffHJgHnpLsRB9DhsiRBIJcwrgXK_HNeWh7M-DydmgLemVphakL44cCIMdf0aVZcMuAUNlpnFGB_oDBlUw9BR_EKF_5s1X-t88lJU1neoiZaodGp_9ozAZcGoxv3LxGFMDFrGpgrv6LKixC1KuMbJH55Eq1iY-dmpbRWAj22kgqFJ70sBTYqgvxsuSs8_qVjG0XE3wQkKMpPT0sac5i9wtaJaeB7XJYcqqopyVlyufZiNeRnWhl6z_WEdSQ6RSOSBAjWwrbXCYTawwOBR6D96GTT9Us96-aSFmSGohSXP3-V2Q1A2IHKpWtM9yhi59RVgYS5PN3zB-I4r4opJfYDv_LQK-hVfQa8jRgxd0qQ0TnlkxZhQEW-26STBTh_1u44bd4gjJ51Rp717T5G1ygcHl6xg3V6-C3h6cyi_D3IldeUkGauysDWQdlT6xt1KhTS4ggthIUQco_dWQvrdgUSdYKZoArY7_4Lh2usTNQkdCzXAHmatJtg3575LVI97tBV-_Hdp3MqROWmJ_hRMbu96ChsOBRMqQrbOpKfXnTPGugurEoe6jdUt-Hx_EY1aejgt9GvW2Ur2N7fQnljNuaRjPhbbFOAOPXWoJW0KfJUiR_3lCjvD2PxscbhS8QhMkUQRfRKwoy3tz6NJCtCJgEsbDxArRz9aKJ98ZvyBLUxT2Ws32wm3X3AFyM3cBEOoX4U_csmN3rwszqBP4x1U3Q1ZyRciLSvM0MIyByWtLkXyQ1zHv1tKKJr17WmKfxfqHg8WwBu2oDvnuM7eMjnlauMk4FNQq1KidGxNEAVFFdnqB1ZXyBQRCs5G2Qj8B4IbUVr13K2yV6Mi9UggrfrtbLGG2fJcuq5e4S48i1isbV0xS2LGmt1Bo_ONQefQgWxsCPz5_FVp7tSNO4Uw0JlMBLLMhFaCQbLq-EHTMUwEZ-U10R6Y7m2LEcLkHSv8uhBUMyLAMg6ZImrFH43Czu_t9M08xk5kV6XcfTx4XzsL2kzdZQ1mQn9EWdIl0ivOHeSMeJs2jQRdsKlQaMK65FBPXVwgG9pKkt2zOmOdCdAf4CTQAts92ei4N0w4w825wf_sWRvhA0fjqeSFN02OFvBUlwTga4OWqp82Hc0mkawikfnUpuw&opi=122715837)

This module implements **cyradm** in Perl. It is a shell around Cyrus::IMAP::Admin. Commands are provided in both Tcl-compatible forms and GNU-style long option forms.

## Commands

"authenticate" ["--minssf" *N* ] ["--maxssf" *N* ] ["--mechanisms" *list* ] [ *user* ]

"auth" ["--minssf" *N* ] ["--maxssf" *N* ] ["--mechanisms" *list* ] [ *user* ]
"login" ["--minssf" *N* ] ["--maxssf" *N* ] ["--mechanisms" *list* ] [ *user* ]
: Authenticate to server. You must already be connected to a server and Cyrus imapd will refuse to allow you to re-authenticate once you have authenticated once.

"chdir" *directory*
"cd" *directory*
: Change directory. A "pwd" builtin is not provided, but the default command action will run "pwd" from a shell if invoked.

"createmailbox" ["--partition" *partition* ] *mailbox*
"createmailbox" *mailbox partition*
"create" ["--partition" *partition* ] *mailbox*
"create" *mailbox partition*
"cm" ["--partition" *partition* ] *mailbox*
"cm" *mailbox partition*
: Create a mailbox on the default or a specified partition. Both old-style and getopt-style usages are accepted (combining them will produce an error).

"deleteaclmailbox" *mailbox id* [...]
"deleteacl" *mailbox id* [...]
"dam" *mailbox id* [...]
: Remove ACLs from the specified mailbox.

"deletemailbox" *mailbox*
"delete" *mailbox*
"dm" *mailbox*
: 
  Delete the specified mailbox.
  
  Administrators do not have implicit delete rights on mailboxes. Use the **setaclmailbox** command to grant the "x" permission to your principal if you need to delete a mailbox you do not own.
  
  Note that the online help admits to an optional host argument. This argument is not currently used, and will be rejected with an error if specified; it is reserved for IMSP .

"disconnect"
"disc"
: Disconnect from the current server. The prompt will revert to "cyradm>".

"exit" [ *number* ]
"quit" [ *number* ]
: Exit **cyradm** , optionally with a specific exit status; the exit status of the last command will be used if one is not specified.

help [command]
? [command]
: Show help for "command" or all commands.

"info" [ *mailbox* ]
: Display the mailbox/server metadata.

"listaclmailbox" *mailbox*
"listacl" *mailbox*
"lam" *mailbox*
: List ACLs on the specified mailbox.

"listmailbox" ["--subscribed"] [ *pattern* [ *reference* ]]
"list" ["--subscribed"] [ *pattern* [ *reference* ]]
"lm" ["--subscribed"] [ *pattern* [ *reference* ]]
: 
  List all, or all subscribed, mailboxes matching the specified pattern. The pattern may have embedded wildcards '*' or '%', which match anything or anything except the separator character, respectively.
  
  Mailboxes returned will be relative to the specified reference if one is specified. This allows a mailbox list to be limited to a particular hierarchy.
  
  In some cases when the '%' wildcard is used to end a pattern, it may match an entry which is not a mailbox but which contains other mailboxes. In this case, the entry will be parenthesized to indicate that it is a root for other mailboxes, as opposed to a mailbox itself.

"listquota" *root*
"lq" *root*
: List quotas on specified root. If the specified mailbox path does not have a quota assigned, an error will be raised; see *listquotaroot* for a way to find the quota root for a mailbox.

"listquotaroot" *mailbox*
"lqm" *mailbox*
"lqr" *mailbox?*
: show quota roots and quotas for mailbox

"mboxconfig" *mailbox attribute value*
"mboxcfg" *mailbox attribute value*
: Set mailbox metadata. A value of "none" will remove the attribute. The currently supported attributes are:
: "comment"
: Sets a comment or description associated with the mailbox.
: "condstore"
: Enables the IMAP CONDSTORE extension (modification sequences) on the mailbox.
: "expire"
: Sets the number of days after which messages will be expired from the mailbox.
: "news2mail"
: Sets an email address to which messages injected into the server via NNTP will be sent.
: "sharedseen"
: Enables the use of a shared \Seen flag on messages rather than a per-user \Seen flag. The 's' right in the mailbox ACL still controls whether a user can set the shared \Seen flag.
: "sieve"
: Indicates the name of the global sieve script that should be run when a message is delivered to the shared mailbox (not used for personal mailboxes).
: "squat"
: Indicates that the mailbox should have a squat index created for it.

"renamemailbox" ["--partition" *partition* ] *oldname newname*
"rename" ["--partition" *partition* ] *oldname newname*
"renm" ["--partition" *partition* ] *oldname newname*
"renamemailbox" *oldname newname* [ *partition* ]
"rename" *oldname newname* [ *partition* ]
"renm" *oldname newname* [ *partition* ]
: Rename the specified mailbox, optionally moving it to a different partition. Both old-style and getopt-style usages are accepted; combining them will produce an error.

server [--noauthenticate] [server]
connect [--noauthenticate] [server]
servername [--noauthenticate] [server]
: 
  With no arguments, show the current server. With an argument, connect to that server. It will prompt for automatic login unless the "--noauthenticate" option is specified. (This may change; in particular, either automatic authentication will be removed or all "authenticate" options will be added.)
  
  When connected to a server, **cyradm** 's prompt changes from "cyradm>" to "servername>", where *servername* is the fully qualified domain name of the connected server.

"setaclmailbox" *mailbox id rights* [ *id rights* ...]
"setacl" *mailbox id rights* [ *id rights* ...]
"sam" *mailbox id rights* [ *id rights* ...]
: Set ACLs on a mailbox. The ACL may be one of the special strings "none", "read" ("lrs"), "post" ("lrsp"), "append" ("lrsip"), "write" ("lrswipkxte"), "delete" ("lrxte"), or "all" ("lrswipkxte"), or any combinations of the ACL codes:
: 
  l
  
  Lookup (mailbox is visible to LIST/LSUB , SUBSCRIBE mailbox)
  
  r
  
  Read ( SELECT/EXAMINE the mailbox, perform STATUS )
  
  s
  
  Seen (set/clear \SEEN flag via STORE , also set \SEEN flag during APPEND/COPY/FETCH BODY[...])
  
  w
  
  Write flags other than \SEEN and \DELETED
  
  i
  
  Insert ( APPEND , COPY destination)
  
  p
  
  Post (send mail to mailbox)
  
  k
  
  Create mailbox ( CREATE new sub-mailboxes, parent for new mailbox in RENAME )
  
  x
  
  Delete mailbox ( DELETE mailbox, old mailbox name in RENAME )
  
  t
  
  Delete messages (set/clear \DELETED flag via STORE , also set \DELETED flag during APPEND/COPY )
  
  e
  
  Perform EXPUNGE and expunge as part of CLOSE
  
  a
  
  Administer ( SETACL/DELETEACL/GETACL/LISTRIGHTS )

"setinfo" *attribute value*
: Set server metadata. A value of "none" will remove the attribute. The currently supported attributes are:
: "motd"
: Sets a "message of the day". The message gets displayed as an ALERT after authentication.
: "comment"
: Sets a comment or description associated with the server.
: "admin"
: Sets the administrator email address for the server.
: "shutdown"
: Sets a shutdown message. The message gets displayed as an ALERT and all users are disconnected from the server (subsequent logins are disallowed).
: "expire"
: Sets the number of days after which messages will be expired from the server (unless overridden by a mailbox annotation).
: "squat"
: Indicates that all mailboxes should have a squat indexes created for them (unless overridden by a mailbox annotation).

"setquota" *root resource value* [ *resource value* ...]
"sq" *root resource value* [ *resource value* ...]
: Set a quota on the specified root, which may or may not be an actual mailbox. The only *resource* understood by **Cyrus** is "STORAGE". The *value* may be the special string "none" which will remove the quota.

"version"
"ver"
: Display the version info of the current server.

"xfermailbox" ["--partition" *partition* ] *mailbox server*
"xfer" ["--partition" *partition* ] *mailbox server*
"xfermailbox" *mailbox server* [ *partition* ]
"xfer" *mailbox server* [ *partition* ]
: Transfer (relocate) the specified mailbox to a different server. Both old-style and getopt-style usages are accepted; combining them will produce an error.

## Notes

GNU-style long options must be given in their entirety; Tcl-style options may be abbreviated.

Tcl-style options are provided as a compatibility feature. They will probably go away in the future.

Multiple commands can be given on a line, separated by ';' characters.

All commands set an exit status, which at present is not useful.

Unknown commands are passed to a subshell for execution.

The Tcl version of **cyradm** is used for scripting as well as interactively. While this is possible to a limited extent by use of the "run" method, scripting would normally be done with "Cyrus::IMAP::Admin", which is far more flexible than either interactive "cyradm" or the Tcl scripting mechanism for Cyrus.

**cyradm** understands **/bin/sh** -style redirection: any command can have its standard or error output redirected, with all **sh** -style redirections (except "<>") supported. It does not currently understand pipes or backgrounding.

If the "Term::Readline::Perl" or "Term::Readline::GNU" modules are available, **cyradm** will use it.

An alias facility is implemented internally, but no access is currently provided to it. This will change, if only to allow some of the predefined aliases to be removed if they conflict with useful shell commands.

## Author

Brandon S. Allbery, [allbery@ece.cmu.edu](mailto:allbery@ece.cmu.edu)

## See Also

Cyrus::IMAP::Admin Term::ReadLine **[sh](https://linux.die.net/man/1/sh)** (1), **[perl](https://linux.die.net/man/1/perl)** (1), **[imapd](https://linux.die.net/man/8/imapd)** (8).