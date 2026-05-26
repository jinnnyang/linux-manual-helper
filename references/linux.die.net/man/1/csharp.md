---
title: "csharp(1): Interactive C# Shell - Linux man page"
source: "https://linux.die.net/man/1/csharp"
---

# csharp(1) - Linux man page

## Name

csharp, gsharp - Interactive C# Shell

## Synopsis

**csharp [--attach PID]** [options]

**gsharp [file1 [file2]]**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=Cv3FV9Y0BaouPHcHu_tMPnfjo-Aie4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAp0qKCVbv4M-qAMByAPLBKoE-wFP0BEunPv2ERqJFff2jfRp85BHhqhIFqtIldNngne4ppsdZ7ZP759BAFNtW8B3CtyDL4KI8qXAUPy_BVLYbvfzsb7kBG4fNVguBzYKfd3kKvYWbvmg7u52PwHI1x8ht9iN275LchhhNKXQl2c1X9U5SIfRr4_bG9J7whRHm4VTXUaXs01vutppb90wrpxkf455B8GSvGFfb7OuDraSrcXIj1yRmp-fbFUg_nxEtBz75waPGlrTK37Zw02qzeFk58UlhqYVG97kl-y-heLXZ9SdSBnN4OaFP1bFREDFHVv0FICZ58ltJG84uq4EKiudqS2liieYEfAd21VBgsAE8-OL794FiAXt6_uNWIAHnLTptR2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WNfo98LjsJQDsQmVx9MsyMnzR4AKAZgLAcgLAaIMECoOCgyO37ECleKxApbisQKqDQJDTsgNAeoNEwjd5vvC47CUAxVBt38EHR08Go_wDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE&num=1&cid=CAQS9AEABaugfS4_UyzGr1CT5rkhARDyAOhuGAKpGU_pmyhV2ugVGhHj6zi_KrFSsLJzGoMlDD9ge6OE17iqGIfF3cMboftrZq8d5OvZJ41M9zXEzlFiX69JApS0EAvj4gs65ALFbqCRDd1XDqmpWg84WeWZ1NqRAQ_BwKTltJbLZ37oyIzZi34Xs31CaI6kWqoZ_gTiEUZvA_5Io0_9Q3z05Kc-IFLDB0_Af0vbKcUXmrqAqP3TiRASpSoK8EULg11nHmWkYaerIU8s5kwsGXceKPbOOxr5uj0spAMX67kC3WCrixLX1rAv3lKBit_8WWeFhUu0IIYCGAE&sig=AOD64_1d82chM-3IV8sZPnFCzz4YMj44DA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIy937wuOwlAMVQbd_BB0dPBqPEAEYASAAEgLu-vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUHAMGWWpXIfwB6diq0WfBWFvNlnHQs9g1KkC08RShn9RpBBLoR57k4WuAAedOWoz6aBfGocKWraxqQaLnXoO1I4rH5J5ZzLwCD_LoytvypxbnA49gEKB_H0meLat26SuFc2sQG2D9F_p44dexaVtZOfa2sbUlYXDWKlydA_e-FWb5zIlSYCn9aWSMYxwm2Palv8KqiXHum1uexoMu1XklB_OYKbMRfXcViOrFNk6nFtGUlcIUyYvbn5sKhJirhh-t9kNFWjcrL3A-BO0MPwsP0oQwKv2c_a3HduEzYDyRXvrL7i4MRfOAKNVmoX4od0fXPrt5fCtExxU7WeFrQXlqOyFP_dhEnos2Pl-J9Co9uLiAAxPT6g1--3qf1ua9ZCYZ9zACzCH-63Khvf5lPhbkh5IrG93UVPillC9IZ_8u4lIekhfIF2uxlmmp8TUPiP63OhdrCmu2iVprkYz376wnA0m6mv7BdgO-uNXCJ2oxP53Tb2e5pqYE5H7qKkViYQvMHXP1pFE3VJzMS9F1SVJeC2Pz24byffHe7E9t4Eb2KpT1xjbj7pQsNGDjaKmHR8gNXzminzp6xpjtyt8YnjNKaHTzD6YyTfQabBGvSqEofhQQ3bXVfBPNb15hWzFOdTYPZrkSDTVby_tVnqzLQ6IwUCfaHIfwydfV01qk68xEZibwTEpzUJ5aAqC4GA1VI69QRKIq0leuQ4hGConxg8VS1TgyTsKqIWQsh7SXNXa3u-OyLM78Cz0-rDigBYnqvMZJDSsYZTL9GU3kErMxZ2sXMJrPNEPXOWoihMjnkegrBVRrY1dcFifL3LGG6tnkv1mE9cgNFqJFRR-wsK_FSmASchznBx0idMfs6n6o8yuFNaHSTdSWcUx7PNus4beZHbX1eqAVenmhI8voXsL_uqaxkdM5-EIv_JgLXWEwVVzK-zJLi0xxtgP13Cl2889KvtHan78AO__Ykf9GANiWj-MsTrKu93da04Rg4BaTqyVN2tu-T3cxViViJOgMj8Muz4vgPzxTMPNdXGLzQoPneCPQ7XlAnqUMAWDGcPAqzM3r3Y8QXdy61A211d101w4PENFVCT4THk9ok1m8z92Vy74Io4JjmEcY_fOiN06UC7jx7oMB9uhbjdYP6WTmfeG4zQEY8sv6iyPw0oHmNWf0DfoXLGKWsHsV4kqCCC_ctXmSWmHFtM0MIhe8qoAqxdybsbwR79H2b4Z-u_adM5NvmbjB4qFRt1GDlv9_ncor0OjklgOAd5eXy-CP-ivnfzEDAdAZNAQUZL8FJP57Xk_niP2fElQ5RAG1ub6rGA3GmCT3rrlkZNegfC6Wy9I4eNL_IVXo2cla6jglBIanMNmrDS2WVGI8-LhHEGKUaVvQX93DYTNEx74_MkoITpGKDcjHldJVkcdd3a8Q2WiI4gYNhZKmxzOM9fJMK8EcZy1k_zimdWiAmILvBVSUS-uS6lxz9TI09-d3I-r-RubFp95W0JfopNreQMT6XKniUrb15bwnbHJ_rvhtTL732dGngqfdN7KC-M_VuL4m5Juxxo3lGnKK3hulqOYWrTMQzNvia1nGfp4YQQVA1mas6rc9aMFeyU2qaCQ3dT7W220ZqckAPDtwfTJUwsZEwUOO-FUmsEFXuyPauX2KO867UQdJyWSH747hILeGjd1NpBtWcW1nCZ2ULMtlhFUum-rAeUS5VgHwH36J2LSIGl38HlI6U5OR3zzhA3skDxgGq1gaUjZitRj6vPUeKn6IxyN1S9y7Mownqp1ozkhr3MyN3nP6ldjLaDFkjXzavJhripLF0dJ_pub5YkCv6tqD1Alz7iFvkQG8Z1-IVJ1FE0UEyiR7e0SGCrZlE1iQZ2eL8KwLSVznAmJ2c2-SEjqrhaOR8Sq5YRIYVJHOjW-bRMhHkvMphMzajjw8-tICWELgOp2xnMquLHg14RbolUV4qfzAaVevYdjPuFLViSbQsxTolHrLodKiIrTBV569HgK9UztYUZEsbx1uaNr_Fd_h5svItGORO8BgRt1rX_RX2EjZ5KC3ymE1bAgvB8NALbNbAF72n1bzvlvmwDXHtZDV5qAkb1Pw_VXXe87SxRH_1l0ei1zZWeg3QeOpVSUEVAueEO0rwZbVbhSOm-gRf4IqL9-n6JrP6bRnljALTR3qUNyyw_yLq2csLN3IjNA3SSfE49d7tn7yIX6LX2yWEUGWF_cPlapSzqzZOTJjV2SLG51-SbDupzvzUS3oA-kBELfAHeBBvmhky2LJYrw6fJPl-Eb6bVvDz7CZ0R9rXhYYJc80FgUkN2TrSaxL5uGRrgUo0uRAJKx0ZBdjl_LpIuUZgpSDCw0KoyKPcgoRZod1YS0tI1sY9cYakYWaRlWWPkDziBcc09AM7TedtcObAhA3L2YH6uzmj4kyKl4vtP8kocBbCAUB2VWjjXoK-L58-Tl2obOBEob5GZVYvh0ku9stgBv6LEyAAST5CUokobafHjVi8o3UCDg4T-XrsmIAJFayJe9DtIrfxniUsI7hjLf_iLwt6Q7tNvU0VTe1BpT-BntB3L7WysUY&opi=122715837) The *csharp* is an interactive C# shell that allows the user to enter and evaluate C# statements and expressions from the command line. The regular *mcs* command line options can be used in this version of the compiler.

The *gsharp* command is a GUI version of the C# interpreter that uses Gtk# and provides an area to attach widgets as well. This version can be attached to other Gtk# applications in a safe way as it injects itself into the main loop of a Gtk# application, avoiding any problems arising from the multi-threaded nature of injecting itself into a target process.

This version allows a number of scripts to be specified in the command line.

## Options

*--attach*
: This is an advanced option and should only be used if you have a deep understanding of multi-threading. This option is availble on the *csharp* command and allows the compiler to be injected into other processes. This is done by injecting the C# shell in a separate thread that runs concurrently with your application. This means that you must take special measures to avoid crashing the target application while using it. For example, you might have to take the proper locks before issuing any commands that might affect the target process state, or sending commands through a method dispatcher.

## Operation

Once you launch the csharp command, you will be greeted with the interactive prompt:

```
$ csharp
Mono C# Shell, type "help;" for help

Enter statements below.
csharp>
```

A number of namespaces are pre-defined with C# these include System, System.Linq, System.Collections and System.Collections.Generic. Unlike the compiled mode, it is possible to add new using statements as you type code, for example:

```
csharp> new XmlDocument ();
<interactive>(1,6): error CS0246: The type or namespace name 'XmlDocument'
could not be found. Are you missing a using directive or an assembly reference?
csharp> using System.Xml;
csharp> new XmlDocument ();
System.Xml.XmlDocument
```

Every time a command is typed, the scope of that command is one of a class that derives from the class Mono.CSharp.InteractiveBase. This class defines a number of static properties and methods. To display a list of available commands access the 'help' property:

```
csharp> help;
"Static methods:
  LoadPackage (pkg); - Loads the given Package (like -pkg:FILE)
  [...]
  ShowVars ();       - Shows defined local variables.
  ShowUsing ();      - Show active using decltions.
  help;
"
csharp>
```

When expressions are entered, the C# shell will display the result of executing the expression:

```
csharp> Math.Sin (Math.PI/4);
0.707106781186547
csharp> 1+1;
2
csharp> "Hello, world".IndexOf (',');
5
```

The C# shell uses the ToString() method on the returned object to display the object, this sometimes can be limiting since objects that do not override the ToString() method will get the default behavior from System.Object which is merely to display their type name:

```
csharp> var a = new XmlDocument ();
csharp> a;
System.Xml.Document
csharp> csharp> a.Name;
"#document"
csharp>
```

A few datatypes are handled specially by the C# interactive shell like arrays, System.Collections.Hashtable, objects that implement System.Collections.IEnumerable and IDictionary and are rendered specially instead of just using ToString ():

```
csharp> var pages = new Hashtable () {
      >  { "Mono",    "http://www.mono-project.com/" },
      >  { "Linux",   "http://kernel.org" } };
csharp> pages;
{{"{{"}} "Mono", "http://www.mono-project.com/" }, { "Linux", "http://kernel.org"
}}
```

It is possible to use LINQ directly in the C# interactive shell since the System.Linq namespace has been imported at startup. The following sample gets a list of all the files that have not been accessed in a week from /tmp:

```
csharp> using System.IO;
csharp> var last_week = DateTime.Now - TimeSpan.FromDays (7);
csharp> var old_files = from f in Directory.GetFiles ("/tmp")
      >   let fi = new FileInfo (f)
      >   where fi.LastAccessTime < LastWeek select f;
csharp>
```

You can of course print the results in a single statement as well:

```
csharp> using System.IO;
csharp> var last_week = DateTime.Now - TimeSpan.FromDays (7);
csharp> from f in Directory.GetFiles ("/tmp")
      >   let fi = new FileInfo (f)
      >   where fi.LastAccessTime < last_week select f;
[...]
csharp>
```

LINQ and its functional foundation produce on-demand code for IEnumerable return values. For instance, the return value from a using 'from' is an IEnumerable that is evaluated on demand. The automatic rendering of IEnumerables on the command line will trigger the IEnumerable pipeline to execute at that point instead of having its execution delayed until a later point.

If you want to avoid having the IEnumerable rendered at this point, simply assign the value to a variable.

Unlike compiled C#, the type of a variable can be changed if a new declaration is entered, for example:

```
csharp> var a = 1;
csharp> a.GetType ();
System.Int32
csharp> var a = "Hello";
csharp> a.GetType ();
System.String
csharp> ShowVars ();
string a = "Hello"
```

In the case that an expression or a statement is not completed in a single line, a continuation prompt is displayed, for example:

```
csharp> var protocols = new string [] {
      >    "ftp",
      >    "http",
      >    "gopher"
      > };
csharp> protocols;
{ "ftp", "http", "gopher" }
```

Long running computations can be interrupted by using the Control-C sequence:

```
csharp> var done = false;
csharp> while (!done) { }
Interrupted!
System.Threading.ThreadAbortException: Thread was being aborted
  at Class1.Host (System.Object& $retval) [0x00000]
  at Mono.CSharp.InteractiveShell.ExecuteBlock (Mono.CSharp.Class host, Mono.CSharp.Undo
undo) [0x00000]
csharp>
```

## Interactive Editing

The C# interactive shell contains a line-editor that provides a more advanced command line editing functionality than the operating system provides. These are available in the command line version, the GUI versions uses the standard Gtk# key bindings.

The command set is similar to many other applications (cursor keys) and incorporates some of the Emacs commands for editing as well as a history mechanism to

The following keyboard input is supported:

*Home* Key, Control-a
: Goes to the beginning of the line.

*End* Key, Control-e
: Goes to the end of the line.

*Left* Arrow Key, Control-b
: Moves the cursor back one character.

*Right* Arrow Key, Control-f
: Moves the cursor forward one character.

*Up* Arrow Key, Control-p
: Goes back in the history, replaces the current line with the previous line in the history.

*Down* Arrow Key, Control-n
: Moves forward in the history, replaces the current line with the next lien in the history.

*Return*
: Executes the current line if the statement or expression is complete, or waits for further input.

*Control-C*
: Cancel the current line being edited. This will kill any currently in-progress edits or partial editing and go back to a toplevel definition.

*Backspace* Key
: Deletes the character before the cursor

*Delete* Key, Control-d
: Deletes the character at the current cursor position.

*Control-k*
: Erases the contents of the line until the end of the line and places the result in the cut and paste buffer.

*Alt-D*
: Deletes the word starting at the cursor position and appends into the cut and paste buffer. By pressing Alt-d repeatedly, multiple words can be appended into the paste buffer.

*Control-Y*
: Pastes the content of the kill buffer at the current cursor position.

*Control-Q*
: This is the quote character. It allows the user to enter control-characters that are otherwise taken by the command editing facility. Press Control-Q followed by the character you want to insert, and it will be inserted verbatim into the command line.

*Control-D*
: Terminates the program. This terminates the input for the program.

## Static Properties and Methods

Since the methods and properties of the base class from where the statements and expressions are executed are static, they can be invoked directly from the shell. These are the available properties and methods:

*void* LoadAssembly(string assembly)
: Loads the given assembly. This is equivalent to passing the compiler the -r: flag with the specified string.

*void* LoadPackage(string package)
: Imports the package specified. This is equivalent to invoking the compiler with the -pkg: flag with the specified string.

*string* Prompt { get; set }
: The prompt used by the shell. It defaults to the value "csharp> ". *string* ContinuationPrompt { get; set; } The prompt used by the shell when further input is required to complete the expression or statement.

*void* ShowVars()
: Displays all the variables that have been defined so far and their types. In the csharp shell declaring new variables will shadow previous variable declarations, this is different than C# when compiled. *void* ShowUsing() Displays all the using statements in effect. *TimeSpan* Time (Action a) Handy routine to time the time that some code takes to execute. The parameter is an Action delegate, and the return value is a TimeSpan. For example:

```
csharp> Time (() => { for (int i = 0; i < 5; i++) Console.WriteLine (i);});
0
1
2
3
4
00:00:00.0043230
csharp>
```

The return value is a TimeSpan, that you can store in a variable for benchmarking purposes.

## GUI Methods and Properties

In addition to the methods and properties available in the console version there are a handful of extra properties available on the GUI version. For example a "PaneContainer" Gtk.Container is exposed that you can use to host Gtk# widgets while prototyping or the "MainWindow" property that gives you access to the current toplevel window.

## Startup Files

The C# shell will load all the Mono assemblies and C# script files located in the ~/.config/csharp directory on Unix. The assemblies are loaded before the source files are loaded.

C# script files are files that have the extension .cs and they should only contain statements and expressions, they can not contain full class definitions (at least not as of Mono 2.0). Full class definitions should be compiled into dlls and stored in that directory.

## Authors

The Mono C# Compiler was written by Miguel de Icaza, Ravi Pratap, Martin Baulig, Marek Safar and Raja Harinath. The development was funded by Ximian, Novell and Marek Safar.

## License

The Mono Compiler Suite is released under the terms of the GNU GPL or the MIT X11. Please read the accompanying 'COPYING' file for details. Alternative licensing for the compiler is available from Novell.

## See Also

***gmcs** (1)* , ***[mcs](https://linux.die.net/man/1/mcs)** (1)* , ***mdb** (1)* , ***[mono](https://linux.die.net/man/1/mono)** (1)* , ***[pkg-config](https://linux.die.net/man/1/pkg-config)** (1)*

## Bugs

To report bugs in the compiler, you must file them on our bug tracking system, at: [http://www.mono-project.com/Bugs](http://www.mono-project.com/Bugs)

## Mailing List

The Mono Mailing lists are listed at [http://www.mono-project.com/Mailing_Lists](http://www.mono-project.com/Mailing_Lists)

## More Information

The Mono C# compiler was developed by Novell, Inc ([http://www.novell.com](http://www.novell.com/), http) and is based on the ECMA C# language standard available here: [http://www.ecma.ch/ecma1/STAND/ecma-334.htm](http://www.ecma.ch/ecma1/STAND/ecma-334.htm)

The home page for the Mono C# compiler is at [http://www.mono-project.com/CSharp_Compiler](http://www.mono-project.com/CSharp_Compiler) information about the interactive mode for C# is available in [http://mono-project.com/CsharpRepl](http://mono-project.com/CsharpRepl)