---
title: config_clock(1) - Linux man page
source: "https://linux.die.net/man/1/config_clock"
---

# config_clock(1) - Linux man page

## Name

config:clock - Configure system clock settings.

## Synopsis

config:clock [options]

## Description

You use the config:clock command specify system date, time, and timezone settings. A full restart of proxy software occurs when these changes take place. This command requires root privileges, see config:root command.

## Options

The following options are supported for the config:clock command:

**date <mm/dd/yyyy>**

Specifies the month, day, and year.

**time <hh:mm:ss>**

Specifies the hour, minute, and seconds values in the local time zone. The hour value is in 24-hour format.

**timezone <number from list | list>**

List the available timezones, or specify the timezone from the numbered list.

## Examples

**Example 1. Specifying system date**

```
traffic_shell> config:clock date
DATE: 10/14/2001
traffic_shell> config:clock date 10/15/2001
(Stopping Proxy Software)
Changing Date
(Starting Proxy Software)
DATE: 10/15/2001
traffic_shell>
```

**Example 2. Listing available timezones**

```
traffic_shell> config:clock timezone list
0   Africa/Abidjan
1   Africa/Accra
2   Africa/Addis_Ababa
362   Pacific/Wake
363   Pacific/Wallis
364   Pacific/Yap
traffic_shell>
```

**Example 3. Specifying the local timezone**

```
traffic_shell> config:clock timezone 109
traffic_shell>
```

## See Also

config:root

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVGDS32xNMPFuWNpbAF0SbIsXIPGj5P6uVBrfg-EEm5uHXkXkyBv2nuESLOaTgd_GKGVcOksUwY8F_vGiBEmpmv5XI4aBoAvp435IWANP3L8_4b6n4n9PIHrxq_5I-upUWQN_6ej9jOJCwKxySkpR27NUy4h2CJwhXfctnJmO9GGoZlWsASIdpIUIYeQtTgRzB2vBmYUgVQM5Ybwij6w6Cz56zvrdd6pLR7utqT2M_7yZegxUyMLdJ3kfPKl7p89cU2ZyAGmKoRe4HWqQdMA95r0TTIW8EGZ-ndhsIZ18RhyFnWFZLYMc79Mc_AwGaIWOg3rVdHMRjeBS_hWkoV_bSqR671eKyjTSFflRQHkE1TrTRZBZV4ca8oDVkgURVTk03qGZ4f-RMbxDkICrTorOucUOVqWnKkQ9axdWD40djr_qXf-IlbHxXeONJ4fT2Vbq5jYtDT-FSBg5zPz0OQbiDzduuBiGuNEosPsLgJONS9ZCjbByn-Fke_iO6K0BZRknYv_BuqRcfZ6HeQJwNqbXlYHasEM0HaItr2tQJCoz3h03A-HBPcLic6moWEEL5jZv5Ht6wk7v8obOuhQODthAR6t1SqFtE3u46exnFXgd11NKNBc-_SyrSIKT4tKqhxnDiPdj2wOk6XGehCIN1vgWLjdbuyPX_7_rmWgGRejTJsUQvBVG2arjcv5xzJvMSdcrFtQDO7lInPYv5zuHQxj7pk22WAWZsCPUN8NP8Jn68tLiLgM1BFxqQyhe7WvUjtS9rDp17va0H0xW8QZtdW2CJ8VCm_6OcB2o7kKY-Jm-9uHi_VBS-A4XB2V7pxxN3WoK96E8GkeLnrvi5tqmafrXQBrRIFDtUlkAw_k6vNQe3Cljm7KsPopXzVAh_qLwabgjGcFVNK_Up1m-WNKwQFEfw_5Fd6WuKXEfHimLolcqnF0Jz27Cj7sXZho7svfAgqFHKQSnd-IF_4C9bIv0m_VG1Z-7niZi5YuEbHRLxHn4FAe3ELJq4Ri1buDVLMZnDxIM2VCCzDNxTv5SDes7Bo2csGxq5SbdJLPRcc67TEqmaqYP12EpAWSGryK_zHna-8-ntXdCM6nNj70pVJGbGaqwGNSuSjqiFT-ibgGXsPeXwQw0PxOH9vIO97_dddKIZRYWd8FOLwtwLPBvLYjgj2-XiPnjsOI8P5MEzPloUvIr_k3ztWr_zsT9jmoBP7B97t-M25ArF5LfpXlq5Lt18-PDxVl2grue_GCjB95IewZV9MD_vPXs6kCLORNcHUI07Gie85tlbtJetGLRyyCifYyP0_QJO46gvwudMV-r9eNVSZAv70S5X5-jN8VjPzRJXQR7UvqiMQvXkdFn1qlOC2DZfIkIOCSt9bMlUWCVgQsfL1SqMdJkaeOK4eSNzaZKNZnELj92TP1FY87yJwhjxXqQarReE869uulmcIK27D_H7oLzyynyeWP1yavWYxIeqwceyOgAY2nJrQO7nD37lWAjWjRNtgZQLC39Hr_ebA2HCO4VIIPgfo1NOKU0Xg289bNV4tnE42rnwS37soocVHghm8ovj0opQSBFqh2y_6rNHR754ZlkKOvFCnMtydkb4Cf_0nMV_2V1UZjOaXbDfxaIlc1R17VuEBjzvBxMZBtdjYjYpELbUCUE2tYtlVlyP_gymT7mXKL2pUwPAlPPdA497iMk6IHsDXYQmXiyG3rktBNkbUPoZaZlMWrjJyjbl82A-MLakAHB-petdqlSXwA7tvEzSA-Ct3_o9uLkw731F_ogh5xGqPeFwhGq_ejv-6oUU30IZaz6r5wbkbogrHirnRsDh1FsyMDzbH4ncW7TLFLySt4iSMQ6n5cGkWSqQBCHFwaUPtd_iUAOhrwz5zmLIrYeZrvGDVKEL0a9Ar3yMhlDcw0diE27Jtwo4ShoNTqsQ0jYAFZKnkbLYqBejJcu_jubHAiTTPyhTlCFDMxCIT52JtLTGasi092krKOqYHRagtH2qMDIJ12vRjR7CIQGvcaMGksHaB-SuaLwfFxLBBFYy25NMWLfzO5eoCdAT7nk7TrYp_KG_mB_MfsZ-bisCsQB6OORyG4ki2_HKW5K45rweYhDlvl7gMvKML8ymD90XFL1ZQBsuXv4-KZKmhNu4D5ONls8iSMHjI-bW-qxCBJBIDta7-1aDi3GwlJdj5_zjkv3L6KZ54ISzHxWM3lVjRNshS_wBGu446VTQqVm4I638IKEgez2JRoZM74dqA-DdjI3GXpk0gBABhFqO4h7kpGy5uq2NGbwI4MtZ1vrVppf-Fn4KVeElGElbe8NROx1xa7C3-hMCj4rAQaVeC3CmD-vlnwRGtbDkjh0AzrLPeDezf7EtC70rY1ROUS1UEj-5xdFbqx89BsT8twZWZ3pJElEoMzgL_yU00IeDdNQZjcXR4QDzkdnBWB9wg4nQ_x0e7hbx6KKYG50Zq0PEcaEmW2kXNAa8fKZjsNOX6TpHmmSpSvFdVwQlQZZvhVcEpgeIrI_BPzNnuofEDIH54f1F8CI7XffHFD9qojjth&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-_mp50VsuID6rhead8b4UZkGK52GZTKQf_aFRyt4bLtw45KRRL7uP9asoUKqDLT7HW73rVZ_L52PfSF8vTk3r7aQsdA)