---
title: "mke2fs(8): create ext2/ext3/ext4 filesystem - Linux man page"
source: "https://linux.die.net/man/8/mke2fs"
---

# mke2fs(8) - Linux man page

## Name

mke2fs - create an ext2/ext3/ext4 filesystem

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLTzY2WnFQdHBRREZZdVY3Z0VkZTRnOE9BGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES3RAKzhBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzbTdYaDlZUllFV0hXUzI4ZTNNSWd5Z1h1dXE0OXVWNHl2TWtEUHpDUWdQajFUcFhVbGlUT0Y4OWVmZlI1UkZpTU1hM1RTQ0dkeWcxREhOdks1TWNyLUxrbU9zWFIwNEl3SFhEQWo0bUFQczB6NWZwRzg4NmoyUmpfMnNhQTNQUlhGSFktYmk5RmNjQ3Nkd2ZIb0stc05PbzV3YWZjeGhTMmRqaHl4QjBMM2NtQ19hUDZBTWdIOXB5S0haNVJFa3M1MDBfZHh3aW1mVzdNUDNna3VmRVdLUTFKVDc1Zi1BX3VyYmI1MVk5RFppbGZNcmkzUEY1Qm9iSTVuQm1JY1B1QjBBWUxSSkNYdVp4V3BfdlRYeGo3Q3c2Qzg1MkpYVXRiOWhBLUcxUlJEbmliM2lRVzZIWGpMQTJNNVY3cEpHRS1CcEZnZHg2ZUdfVmVOTU45VkRsOVI0Y0c5MU5uRDI3bmh4ZGpmWWdJS2hOUk1RaUhrdWZMczlULWFDOGlTalpBdkZBSDdJT2hadHR1cnBNajhpQjhyNnFKeVNYUVh1X05nc1U3SEdJc2NuTU82NUpJNHVIWHdPV3hoSWRoWVVvQ1dWajJMb2I3YzJFUlp5ZkJ4Z3NPM05uMy1sOExfdEx6ZGR5TnpVd2RGMzVZbC1pQlpwY0JwZUFUQU9wTDhGUmFmRjJnMlR4UHhJN1AyR3VodGZCNkZmbVgzT2tmSTFreHVMT01kcW5uZ1NSZWVyOUFKb05jSUpDNzRmQklxeVR2Vnp0Y2VCZnZFNUFsUWNnc3EyOXZkR3piSFpmcGRSQU5NZjhsc3VCdFdIQi1YLXBnNVNzMTBUdTY2QXpYc0lHaTlfWk9LcFhpdExzXzVUQ0Q3dmVxbGNQMDRZUnd6TzJpa29DSEhiUnpscHFpel9rUDFyLTl0MEJhd25ZNVlvN2pmaVVFU3dvNXhSN2V0anhZLUpaQjVWTDhtd1hHdm1KZUZva3p5c1hZWi13VXdoOThHS01fLW52bEh4d3hkbTV6UjJRNk5nUVA1ajcxQzRDM0Y3SFcxcjAtS0RRR0lDdTc3QmVGMGJGZjNFNUJORHFhekctOWp4Sm9Bb3AtZUZRTUgtMmhGOWJVWkc0eko3TzhsTVhLcWx3Rk9BWGxSRnRnTTYxeEpSQTUyazJxUmFKMlk5Y3g1NUJNRDc4dHhwalE3azVQM3JhLW9PRURQTDJIY1Y0LW0tQXMxMW5RMmRGbExjSkxWMzZzQ0lmYm1ucDc1SXZlTVYtMGlRa2JvSFZwd2RCZ05wODF5NklLX2YyZzFWSkRRcmUwVGtldVFfc005T1hXbkJCTzMtY0FKZTNpRlBCOThOV2VVUndoNU5GLXNMX3RhRnF3Xy1GQ1otdnFEOXlrU3JuVFRiNkxTaGo4Ukc4aXRrcjA0cV9hRk1lNVN4aVNrT3lMSFRpRGpqNXprMXF3RzRfWEp1cU1vVERFSm8zV2ZMUTNManFxRUY0bC1HWjg3cnRxdHJBU1V4X1gzMzVGdE11cjhNbGtLT212VGc3a3IteFZJT2NUZ01DNUlUZ1JYS2Y3MU9XMFhQSFFQdDVEWlJ0UUw5YnVPa3pSSHVJMmxLRWticnp5ci1fMUJub1V5OFFsMTM3YVV1RGRxeXlZUUl6cHZyRG9yZ3JSWW1PSVNrTlpWVzFUYUVBbUFPbHF4UmR2T2dJQzhuQW9PMVJRdVMyT2pqY0pVaEpRSUx0OXNydTd0dnpJNHNfcjVxSm1XazdrX1duVnVOalNpWjQzYXBYZUNmUk8weUkzNDE0TkZINmN1NENRY2liUkUyR3pDTmdSR1RyQl8tS3piM05hOFVBJnNhaT1BTWZsLVlRUEZEMWtVSUlfbml6dnhaaDFTNUszbEhja1o5VUNEREpKaTM3cVg2TFE1VzFnNkl5dGlzMUttX0JUelIyMm9BM1Q5UmRhVEstcG1QbVU5WnYtOE1KX3l4cU50dHh0WWNYQkRGODV3dTJ1d01ZSDFHS1hpT3JDcmx0T25qZDU1cXQ4OVhWWWwzdFdmbGdhejl3YVNCMjd1OFJHYzhBSi04UFktWWx6R2VHeHVtN3V4VG90YWdTNGF2WWVSSHltQ0I0eEJLREJJNi1Ia3pIWUY5cjEtbWV3eFBmRmNHS01qMWdfRHp0OXJtNzBjMkpFUlJib0xZMEVlS1BYbEVwQ1N1VW83RWJGT05LbU51enc0cEhYSFpsZjBPclE3dEVJa1k5ajNzSHhUek52R3prNlBvRTZRbE5VcTFYakx3UTduYzgwMWJHN1Fpak5weC1tWjI3VktOZzVYNDQmc2lnPUNnMEFyS0pTek1aXzBsQkZwa2tNRUFFJmNpZD1DQVFTMGdFQUJhdWdmVmR5Y2tRTmpNWEhQQms5MFJHeWExdDA2cmpqWWt6WmdFSGMxbmRtRkdkcF9DRXpBQ1dBUUFjbVEySV82c0lET01nQ0FPaEFqeXg4QV90X0M0TWItTU1GWTRWVElWWHFOZDFPX3NRVFZHZDY2RnVQajdnWWVSYnZURlh6UEFmY05uczZDX0xJN3BHMUZWSnJKa3hDZlNhVnEwaHplT1U4STFfdFJKQ20yalZJVTF2R3BJZE53YURndjc1Y0xadmRjVVNxQTNmNHpSTDdXejUwRGE2Yzl6UC1LRDZ2cmNWOUxWbllGYVJtM3lsRzY2bk52eFF1Q3FrZTEtckkzNEU5TFk3TU1WaWRCNzExQThLSmwxb1lBURIAGgAgASgAMAQ4ABoeChpDS082NlpxUHRwUURGWXVWN2dFZGU0ZzhPQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住数据安全  
底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEoao21oEauPgCIurur8P-5DywQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAhFZw92Pw4M-qAMByAPLBKoE3AFP0IrnQoHG-XCJxHUf3kOzK308foAYC1XFckWuebwABHmtfFG4FG4R-dPnTwM9j8zz_fyV2FOBpt2ikF5kVZPkoFcxvmVjucRULd2FIg8MVA6H736tsmgXt3mzrh60GX556QM3VEHm_HWHiAMdS0k7-4dUjVMCTBSCgmEiBE2igPbixkkBXorn4ugeVO1OL3MazbbWPPyzFhSdlRHT9-wDiGL3x-I_yEg7oWIT3iY6gWhQxxpq0Swgp2IGJFSKeUMbDQz2S3KOTapOFY2Hf_iKsUtwhmJFwfrvI_jjwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYkZzpmo-2lAOxCZXH0yzIyfNHgAoBmAsByAsBqg0CQ07IDQHqDRMIssDpmo-2lAMVi5XuAR17iDw48A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE&num=1&cid=CAQS0gEABaugfVdyckQNjMXHPBk90RGya1t06rjjYkzZgEHc1ndmFGdp_CEzACWAQAcmQ2I_6sIDOMgCAOhAjyx8A_t_C4Mb-MMFY4VTIVXqNd1O_sQTVGd66FuPj7gYeRbvTFXzPAfcNns6C_LI7pG1FVJrJkxCfSaVq0hzeOU8I1_tRJCm2jVIU1vGpIdNwaDgv75cLZvdcUSqA3f4zRL7Wz50Da6c9zP-KD6vrcV9LVnYFaRm3ylG66nNvxQuCqke1-rI34E9LY7MMVidB711A8KJl1oYAQ&sig=AOD64_0K4iwIlCziqGrxj0RJ4I4kHfk79A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIo7rpmo-2lAMVi5XuAR17iDw4EAEYASAAEgLYiPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskV4VnNP1K7DVx2_fZZKI61UNER0IU6H1-CzVCykgp8fFZZoD4SrMnT5_HaVrsTMrvhpOrXE1wsz3m9tazR7MUM-PyaSiHKqNCcx4BCRM1H4lysSGSg3x1iwGh8z5anv4x7-jijpKSHy2xRoVrJtsxlM1EgcSmw0XOwwpmBbqPTLLh5VoXcvobcRH9ak9a2eFf-Dg9LfMyKDI5OHaYbZCxgg1W4Rk9oPGeD7zCAw998Z1EmJWJB2493POhd8lZTGhLJZmEi-LIL1qCcpfxNVlTHdLRpHgVYGGgXYIfINK8RnBU-KrjsrwgAmj43-vO5E0A7MtzA-tTZYjQ6V8Ry1nLVqhOp4hfGcnHbxBFWGnqqa_kjTSkL90CZAz4HoDc0llE0XTFe8ydDcRic3eurfhG0-U4ah2bazln34A3gMcVyd27qtXormRUeQ4hDF49l7JhpXTzF6fuyTq4nXzuDyITggJJXRG2VmKHQNqltqjgaz_yDHjbdGd0VproyFwuTs12Jym9PXRhPuzjiiERAZwHWfYZ5bA3otk2dJRO9MElUf04UYN_u1ZiAhQsJfcGQiZsFgZBalmSlkFCl0ydTQQMoub3Tu3RIaYsaWgzZ2jpSo-ThvSQZCcCc8_-uQLYIY1cC-XXhTn0P0wZVDDOC3rKgoiEYccxjN5m1E_lqG5Yt_QnDi8fpnVMFq6cCtCd6_OJfHb1w4e-y9dZUOP9rusTgm1m1oQVoOjQVWjZbGzUllEuMFOD_AXJ_i8k7C5YP0a4zaZn6p5vSKwqoLRq9HfEMtfAv9i9nRQesXHEwPqZ5MYjo-WEsxGyU4fbe7qZwmBrRRNjWFOgZBzqK0QaTFgClynEmgMpzT5WyS_59w2HIbcZON6jvALaUKoYVuooCTs-vdw3erHH4FBLm_Wr1Iq-L9VGvU2Try-0yP6JoAmiDxsn80QXQrGwMoJcQ99latPGTOF2cmE0rzl4kT-cm9Jp0i8I1zbeLMENXWWaKVoCU7Nx2rsx1yKq7nJy6TVx9jpshLQAnYbPOgJeIP7bIJGEwPAVyXRBA77ZPcgA-nNhJvPpr9fIReQIM_ibboeVLEqEXiMzEdqdn5BqcaFYE-FwfLx2FEuT3rdDe8a8HLp-PaIniv152SsirrsLArzugvPnRYo1yiGuHdml1iW1CPPvCFNgHd-0XSYeK-m912szYEso7Y2OYO8-92hma-5wm_Pt8ASf7Chpl8zPEBGL0q_x1Rs802Xs_D35sk7nr1OynpYSyDWfMLXwv2ttplbImlSoUnp39NyRVVkcd9-60TgJuiRFXFGP2PC-ICy7OQwcmem7MTKBTxdnUqnmF14xadEYtrG9T09v4ZWFH3xxr8rkyVx1FeK_a4V6gFQm3484V8ioWWQ-xHa5YCZZEuJrSKRqAH4B7FZLaBBCrOTxBKkeNfTqzkS4WKsRCWwbNceqtL9pJSzNuK49UfP-sllpxJnJQM6QX1bKvIBvd3D9dwF7ec4x-j_a03ZvYytcLP5VhxZW_U_LSzM4VKpe5YLPrJZfGrOepBN_nqPmIJexxURAFbdxuHG43tonqvEnwxmvP-AbiqgINp7TtEimqZ4Uc3AuSLh_HCqTwhxEmy03TdAuMsWKJuQIqudwGAubnX80nha6W6glCscdyZOtNjOtIRsDXNvedi51dvhPNvzuoBFjH03FlERUeZZ3UyhNyEd2BbIiDuOwv3omxQWOIXmmBUWphjBzB8gYtcHWGd_t5jW7lNWvmZ91LLGoy3m2ss8PxwBJG8wlfuUvfbS-Idf9Ns4hPv1hVDAqJcBt_R9XZbENYR_lzyiB2pBs_ZkTD8Q-43a4O-gfOsr6vaUZtzk1eelznWOVXdJ3381vDMIiAZo_t_8dkQRUfKbYMdZBUigLAAZ2hpUp3Tl7DgppkofoexjLIgF0flLoXGq8v6rHmDOrFjPXocSzF-9pS0kTQocKgRuLcxw9YTgJutjlhPXH7MSDC46N9BYqGRgIX_umIZtT-51Lvz7qjf9nGsWiMwdXpUDXnRf_bQwEwBm4KboIgtwpHErdxKwjkmw7IipixlWKvdpHdUPbheGhZs-uHnSNKg_OHg2yj3hZNI0GRWQRGZMIqv0etAr9N0C7mQGK6o7dc-iTKX3o57D1m7rEj5zOyCQcgwq3XUZPOthnXGvXIYSQ5QyE2AS7RtWt6cgF6FpHgVEaoPgac_I7r-I_E60DYdT2QNCwUhMR2ztf9J1N5fVbZ6G6twT_Cpz46kU9o65MTPys3LwDUVA2F_IpT6zXTo37C9R2FH8i6AjWemwuwkpAEWqvspVvZ990Av0PHLuS6PtzUCxrvGbB78hVqM4Qc9f0D6EySLi_0SeZ6_PbPvWR8F7nJHqdPQp9Ohna2XDwNPWp9WCHRR19Q2orYLow&opi=122715837) **mke2fs** [ **-c** | **-l** *filename* ] [ **-b** *block-size* ] [ **-f** *fragment-size* ] [ **-g** *blocks-per-group* ] [ **-G** *number-of-groups* ] [ **-i** *bytes-per-inode* ] [ **-I** *inode-size* ] [ **-j** ] [ **-J** *journal-options* ] [ **-K** ] [ **-N** *number-of-inodes* ] [ **-n** ] [ **-m** *reserved-blocks-percentage* ] [ **-o** *creator-os* ] [ **-O** *feature* [,...] ] [ **-q** ] [ **-r** *fs-revision-level* ] [ **-E** *extended-options* ] [ **-v** ] [ **-F** ] [ **-L** *volume-label* ] [ **-M** *last-mounted-directory* ] [ **-S** ] [ **-t** *fs-type* ] [ **-T** *usage-type* ] [ **-U** *UUID* ] [ **-V** ] *device* [ *blocks-count* ]

**mke2fs -O journal_dev** [ **-b** *block-size* ] [ **-L** *volume-label* ] [ **-n** ] [ **-q** ] [ **-v** ] *external-journal* [ *blocks-count* ]

## Description

**mke2fs** is used to create an ext2, ext3, or ext4 filesystem, usually in a disk partition. *device* is the special file corresponding to the device (e.g */dev/hdXX* ). *blocks-count* is the number of blocks on the device. If omitted, **mke2fs** automagically figures the file system size. If called as **mkfs.ext3** a journal is created as if the **-j** option was specified.

The defaults of the parameters for the newly created filesystem, if not overridden by the options listed below, are controlled by the **/etc/mke2fs.conf** configuration file. See the ***[mke2fs.conf](https://linux.die.net/man/5/mke2fs.conf)** (5)* manual page for more details.

## Options

**-b** *block-size*
: Specify the size of blocks in bytes. Valid block-size values are 1024, 2048 and 4096 bytes per block. If omitted, block-size is heuristically determined by the filesystem size and the expected usage of the filesystem (see the **-T** option). If *block-size* is negative, then **mke2fs** will use heuristics to determine the appropriate block size, with the constraint that the block size will be at least *block-size* bytes. This is useful for certain hardware devices which require that the blocksize be a multiple of 2k.

**-c**
: Check the device for bad blocks before creating the file system. If this option is specified twice, then a slower read-write test is used instead of a fast read-only test.

**-E** *extended-options*
: Set extended options for the filesystem. Extended options are comma separated, and may take an argument using the equals ('=') sign. The **-E** option used to be **-R** in earlier versions of **mke2fs** . The **-R** option is still accepted for backwards compatibility. The following extended options are supported:

**stride=** *stride-size*
: Configure the filesystem for a RAID array with *stride-size* filesystem blocks. This is the number of blocks read or written to disk before moving to the next disk, which is sometimes referred to as the *chunk* size. This mostly affects placement of filesystem metadata like bitmaps at **mke2fs** time to avoid placing them on a single disk, which can hurt performance. It may also be used by the block allocator.

**stripe-width=** *stripe-width*
: Configure the filesystem for a RAID array with *stripe-width* filesystem blocks per stripe. This is typically stride-size * N, where N is the number of data-bearing disks in the RAID (e.g. for RAID 5 there is one parity disk, so N will be the number of disks in the array minus 1). This allows the block allocator to prevent read-modify-write of the parity in a RAID stripe if possible when the data is written.

**resize=** *max-online-resize*
: Reserve enough space so that the block group descriptor table can grow to support a filesystem that has *max-online-resize* blocks.

**lazy_itable_init[** = *<0 to disable, 1 to enable>* ]
: If enabled and the uninit_bg feature is enabled, the inode table will not be fully initialized by **mke2fs** . This speeds up filesystem initialization noticeably, but it requires the kernel to finish initializing the filesystem in the background when the filesystem is first mounted. If the option value is omitted, it defaults to 1 to enable lazy inode table initialization.

**test_fs**
: Set a flag in the filesystem superblock indicating that it may be mounted using experimental kernel code, such as the ext4dev filesystem.

**discard**
: Attempt to discard blocks at mkfs time (discarding blocks initially is useful on solid state devices and sparse / thin-provisioned storage). When the device advertises that discard also zeroes data (any subsequent read after the discard and before write returns zero), then mark all not-yet-zeroed inode tables as zeroed. This significantly speeds up filesystem initialization. This is set as default.

**nodiscard**
: Do not attempt to discard blocks at mkfs time.

**-f** *fragment-size*
: Specify the size of fragments in bytes.

**-F**
: Force **mke2fs** to create a filesystem, even if the specified device is not a partition on a block special device, or if other parameters do not make sense. In order to force **mke2fs** to create a filesystem even if the filesystem appears to be in use or is mounted (a truly dangerous thing to do), this option must be specified twice.

**-g** *blocks-per-group*
: Specify the number of blocks in a block group. There is generally no reason for the user to ever set this parameter, as the default is optimal for the filesystem. (For administrators who are creating filesystems on RAID arrays, it is preferable to use the *stride* RAID parameter as part of the **-E** option rather than manipulating the number of blocks per group.) This option is generally used by developers who are developing test cases.

**-G** *number-of-groups*
: Specify the number of block groups that will be packed together to create a larger virtual block group (or "flex_bg group") in an ext4 filesystem. This improves meta-data locality and performance on meta-data heavy workloads. The number of groups must be a power of 2 and may only be specified if the **flex_bg** filesystem feature is enabled.

**-i** *bytes-per-inode*
: Specify the bytes/inode ratio. **mke2fs** creates an inode for every *bytes-per-inode* bytes of space on the disk. The larger the *bytes-per-inode* ratio, the fewer inodes will be created. This value generally shouldn't be smaller than the blocksize of the filesystem, since in that case more inodes would be made than can ever be used. Be warned that it is not possible to expand the number of inodes on a filesystem after it is created, so be careful deciding the correct value for this parameter.

**-I** *inode-size*
: Specify the size of each inode in bytes. **mke2fs** creates 256-byte inodes by default. In kernels after 2.6.10 and some earlier vendor kernels it is possible to utilize inodes larger than 128 bytes to store extended attributes for improved performance. The *inode-size* value must be a power of 2 larger or equal to 128. The larger the *inode-size* the more space the inode table will consume, and this reduces the usable space in the filesystem and can also negatively impact performance. Extended attributes stored in large inodes are not visible with older kernels, and such filesystems will not be mountable with 2.4 kernels at all. It is not possible to change this value after the filesystem is created.

**-j**
: Create the filesystem with an ext3 journal. If the **-J** option is not specified, the default journal parameters will be used to create an appropriately sized journal (given the size of the filesystem) stored within the filesystem. Note that you must be using a kernel which has ext3 support in order to actually make use of the journal.

**-J** *journal-options*
: Create the ext3 journal using options specified on the command-line. Journal options are comma separated, and may take an argument using the equals ('=') sign. The following journal options are supported:

**size=** *journal-size*
: Create an internal journal (i.e., stored inside the filesystem) of size *journal-size* megabytes. The size of the journal must be at least 1024 filesystem blocks (i.e., 1MB if using 1k blocks, 4MB if using 4k blocks, etc.) and may be no more than 102,400 filesystem blocks.

**device=** *external-journal*
: Attach the filesystem to the journal block device located on *external-journal* . The external journal must already have been created using the command

**mke2fs -O journal_dev**
: *external-journal*

Note that
: *external-journal* must have been created with the same block size as the new filesystem. In addition, while there is support for attaching multiple filesystems to a single external journal, the Linux kernel and ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* do not currently support shared external journals yet.

Instead of specifying a device name directly,
: *external-journal* can also be specified by either **LABEL=** *label* or **UUID=** *UUID* to locate the external journal by either the volume label or UUID stored in the ext2 superblock at the start of the journal. Use ***[dumpe2fs](https://linux.die.net/man/8/dumpe2fs)** (8)* to display a journal device's volume label and UUID. See also the **-L** option of ***[tune2fs](https://linux.die.net/man/8/tune2fs)** (8)* .

Only one of the
: **size** or **device** options can be given for a filesystem.

**-K**
: Keep, do not attempt to discard blocks at mkfs time (discarding blocks initially is useful on solid state devices and sparse / thin-provisioned storage).

**-l** *filename*
: Read the bad blocks list from *filename* . Note that the block numbers in the bad block list must be generated using the same block size as used by **mke2fs** . As a result, the **-c** option to **mke2fs** is a much simpler and less error-prone method of checking a disk for bad blocks before formatting it, as **mke2fs** will automatically pass the correct parameters to the **badblocks** program.

**-L** *new-volume-label*
: Set the volume label for the filesystem to *new-volume-label* . The maximum length of the volume label is 16 bytes.

**-m** *reserved-blocks-percentage*
: Specify the percentage of the filesystem blocks reserved for the super-user. This avoids fragmentation, and allows root-owned daemons, such as ***[syslogd](https://linux.die.net/man/8/syslogd)** (8)* , to continue to function correctly after non-privileged processes are prevented from writing to the filesystem. The default percentage is 5%.

**-M** *last-mounted-directory*
: Set the last mounted directory for the filesystem. This might be useful for the sake of utilities that key off of the last mounted directory to determine where the filesystem should be mounted.

**-n**
: Causes **mke2fs** to not actually create a filesystem, but display what it would do if it were to create a filesystem. This can be used to determine the location of the backup superblocks for a particular filesystem, so long as the **mke2fs** parameters that were passed when the filesystem was originally created are used again. (With the **-n** option added, of course!)

**-N** *number-of-inodes*
: Overrides the default calculation of the number of inodes that should be reserved for the filesystem (which is based on the number of blocks and the *bytes-per-inode* ratio). This allows the user to specify the number of desired inodes directly.

**-o** *creator-os*
: Overrides the default value of the "creator operating system" field of the filesystem. The creator field is set by default to the name of the OS the **mke2fs** executable was compiled for.

**-O *feature* [,...]**
: 
  Create a filesystem with the given features (filesystem options), overriding the default filesystem options. The features that are enabled by default are specified by the *base_features* relation, either in the *[defaults]* section in the **/etc/mke2fs.conf** configuration file, or in the *[fs_types]* subsections for the usage types as specified by the **-T** option, further modified by the *features* relation found in the *[fs_types]* subsections for the filesystem and usage types. See the ***[mke2fs.conf](https://linux.die.net/man/5/mke2fs.conf)** (5)* manual page for more details. The filesystem type-specific configuration setting found in the *[fs_types]* section will override the global default found in *[defaults]* .
  
  The filesystem feature set will be further edited using either the feature set specified by this option, or if this option is not given, by the *default_features* relation for the filesystem type being created, or in the *[defaults]* section of the configuration file.
  
  The filesystem feature set is comprised of a list of features, separated by commas, that are to be enabled. To disable a feature, simply prefix the feature name with a caret ('^') character. The pseudo-filesystem feature "none" will clear all filesystem features.

**dir_index**
: Use hashed b-trees to speed up lookups in large directories.

**extent**
: Instead of using the indirect block scheme for storing the location of data blocks in an inode, use extents instead. This is a much more efficient encoding which speeds up filesystem access, especially for large files.

**filetype**
: Store file type information in directory entries.

**flex_bg**
: Allow the per-block group metadata (allocation bitmaps and inode tables) to be placed anywhere on the storage media. In addition, **mke2fs** will place the per-block group metadata together starting at the first block group of each "flex_bg group". The size of the flex_bg group can be specified using the **-G** option.

**has_journal**
: Create an ext3 journal (as if using the **-j** option).

**journal_dev**
: Create an external ext3 journal on the given device instead of a regular ext2 filesystem. Note that *external-journal* must be created with the same block size as the filesystems that will be using it.

**large_file**
: Filesystem can contain files that are greater than 2GB. (Modern kernels set this feature automatically when a file > 2GB is created.)

**resize_inode**
: Reserve space so the block group descriptor table may grow in the future. Useful for online resizing using **resize2fs** . By default **mke2fs** will attempt to reserve enough space so that the filesystem may grow to 1024 times its initial size. This can be changed using the **resize** extended option.

**sparse_super**
: Create a filesystem with fewer superblock backup copies (saves space on large filesystems).

**uninit_bg**
: Create a filesystem without initializing all of the block groups. This feature also enables checksums and highest-inode-used statistics in each blockgroup. This feature can speed up filesystem creation time noticeably (if lazy_itable_init is enabled), and can also reduce **e2fsck** time dramatically. It is only supported by the ext4 filesystem in recent Linux kernels.

**-q**
: Quiet execution. Useful if **mke2fs** is run in a script.

**-r** *revision*
: Set the filesystem revision for the new filesystem. Note that 1.2 kernels only support revision 0 filesystems. The default is to create revision 1 filesystems.

**-S**
: Write superblock and group descriptors only. This is useful if all of the superblock and backup superblocks are corrupted, and a last-ditch recovery method is desired. It causes **mke2fs** to reinitialize the superblock and group descriptors, while not touching the inode table and the block and inode bitmaps. The **e2fsck** program should be run immediately after this option is used, and there is no guarantee that any data will be salvageable. It is critical to specify the correct filesystem blocksize when using this option, or there is no chance of recovery.

**-t** *fs-type*
: 
  Specify the filesystem type (i.e., ext2, ext3, ext4, etc.) that is to be created. If this option is not specified, **mke2fs** will pick a default either via how the command was run (for example, using a name of the form mkfs.ext2, mkfs.ext3, etc.) or via a default as defined by the **/etc/ *mke2fs.conf*** *(5)* file. This option controls which filesystem options are used by default, based on the **fstypes** configuration stanza in **/etc/ *mke2fs.conf*** *(5)* .
  
  If the **-O** option is used to explicitly add or remove filesystem options that should be set in the newly created filesystem, the resulting filesystem may not be supported by the requested *fs-type* . (e.g., " **mke2fs -t ext3 -O extents /dev/sdXX** " will create a filesystem that is not supported by the ext3 implementation as found in the Linux kernel; and " **mke2fs -t ext3 -O ^has_journal /dev/hdXX** " will create a filesystem that does not have a journal and hence will not be supported by the ext3 filesystem code in the Linux kernel.)

**-T** *usage-type[,...]*
: 
  Specify how the filesystem is going to be used, so that **mke2fs** can choose optimal filesystem parameters for that use. The usage types that are supported are defined in the configuration file **/etc/ *mke2fs.conf*** *(5)* . The user may specify one or more usage types using a comma separated list.
  
  If this option is is not specified, **mke2fs** will pick a single default usage type based on the size of the filesystem to be created. If the filesystem size is less than or equal to 3 megabytes, **mke2fs** will use the filesystem type *floppy* . If the filesystem size is greater than 3 but less than or equal to 512 megabytes, ***mke2fs** (8)* will use the filesystem *small* . Otherwise, ***mke2fs** (8)* will use the default filesystem type *default* .

**-U** *UUID*
: Create the filesystem with the specified UUID.

**-v**
: Verbose execution.

**-V**
: Print the version number of **mke2fs** and exit.

## Author

This version of **mke2fs** has been written by Theodore Ts'o <[tytso@mit.edu](mailto:tytso@mit.edu)>.

## Bugs

**mke2fs** accepts the **-f** option but currently ignores it because the second extended file system does not support fragments yet.  
There may be other ones. Please, report them to the author.

## Availability

**mke2fs** is part of the e2fsprogs package and is available from [http://e2fsprogs.sourceforge.net](http://e2fsprogs.sourceforge.net/).

## See Also

***[mke2fs.conf](https://linux.die.net/man/5/mke2fs.conf)** (5)* , ***[badblocks](https://linux.die.net/man/8/badblocks)** (8)* , ***[dumpe2fs](https://linux.die.net/man/8/dumpe2fs)** (8)* , ***[e2fsck](https://linux.die.net/man/8/e2fsck)** (8)* , ***[tune2fs](https://linux.die.net/man/8/tune2fs)** (8)*

## Referenced By

**[debuge4fs](https://linux.die.net/man/8/debuge4fs)** (8), **[debugfs](https://linux.die.net/man/8/debugfs)** (8), **[e2label](https://linux.die.net/man/8/e2label)** (8), **[e4fsck](https://linux.die.net/man/8/e4fsck)** (8), **[e4undo](https://linux.die.net/man/8/e4undo)** (8), **[floppy](https://linux.die.net/man/8/floppy)** (8), **[guestfish](https://linux.die.net/man/1/guestfish)** (1), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[mkbiarch](https://linux.die.net/man/8/mkbiarch)** (8), **[mke4fs](https://linux.die.net/man/8/mke4fs)** (8), **[mke4fs.conf](https://linux.die.net/man/5/mke4fs.conf)** (5), **[mkfs](https://linux.die.net/man/8/mkfs)** (8), **[mklost+found](https://linux.die.net/man/8/mklost+found)** (8), **[mount](https://linux.die.net/man/8/mount)** (8), **[parted](https://linux.die.net/man/8/parted)** (8), **[resize2fs](https://linux.die.net/man/8/resize2fs)** (8), **[resize4fs](https://linux.die.net/man/8/resize4fs)** (8), **[restore](https://linux.die.net/man/8/restore)** (8), **[tune4fs](https://linux.die.net/man/8/tune4fs)** (8), **[virt-make-fs](https://linux.die.net/man/1/virt-make-fs)** (1)