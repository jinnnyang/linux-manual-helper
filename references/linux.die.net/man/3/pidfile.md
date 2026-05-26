---
title: "pidfile(3): library for PID files handling - Linux man page"
source: "https://linux.die.net/man/3/pidfile"
---

# pidfile(3) - Linux man page

## Name

**pidfile_open** , **pidfile_write** , **pidfile_close** , **pidfile_remove** - library for PID files handling

## Library

Utility functions from BSD systems (libbsd, -lbsd)

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNMLVR2cE9qdHBRREZXTUZSQWdkMWJJME5BGAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAES7xAK4BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzbUM5RVhWQ0JyZXAtdnBXaWF1UjJWSV8tX2R2Z21hU0RpRHlCQlVLay1aX1piNkRrUkNvSDBOR3pRXzdLbjVFbURLR1hmaHNZWVpWMkNGVEdsVXRDMjZXNGx4V0NCNUJ1eUZqdzdrV3E5X0U5S2ZjOGEtZFVhRkZCMHlzc0FYVnd0XzlWLTV2d3prbk5aUm9EaTNqN0pabnRmWll6RUdSRnJjX2RoamVUWUJvQ0FueHZYenRXaDVvSW9RV0JiT0hZU19XalNfc0tHNVg4ejB5Z1drTTF4bTdrekJQV2p3WVBUSno0NndHTXl4YVB2X3YzVEVuVndfNGFtUVZzOFFFSExiYzBKODRtNFdubk9oWDhtUjNHcXktQnBoUmdrOVpIV2tyVVVaRktjYmd2bDM2OU1DMU5XQ0NobDl1OVR0Vi1ZSjdycW9ka0VOUVZtOUN3RDhfTm84R0RyZXJOSjhLNWpZRGNxS29tU21NQmVBOS1LUlp3UHAzUXJqc1dwYzh3dnBSRFhiVVBUeEhiNGFzdURDejhsSHBlQVZnMmFGVHUxM1llaWJ2cHhLUktsT25CN0tMb2dTMFZRMHN4ME1OWDYzdlFIMEtJODZSYmlxeFp2NjhKN3U2YVgxRHVEd2tDWjNJT0hURnFlRG94LWNLNmJxVUdNVTQ3Ykw2X1RiQWdwMVdHRnYwaVozY2kwSXdEaGh6NE1pQUY2QV9pQUxObDdnQUc4TmRrSVN3UEVzN1NPcTBxczdMVXdyMm01aGFGakx1aDVLZ21DRHlYeFZpcS0tSGJuTjlQeE83ZjBQVFZ5Rl9sbEJNSTMzeEE2VGdRMkg2ZXVGdHp2YWlwelhJTzlWRnNMODdCenJPcmVFOTA5XzYycGxBcXlLNm9FMWJlRWpVVGdoZjNRYlNwRkpjbUpRVVE2c1ppd1ZoWE9aZXBRS2hDbm51NXE0Q1ZENEtVMGFIckpudGdtUmhSTHl4a0ZPMElkTm00YkFJTjhFemxrM1pEbHd0Z1JyNFhaVkYwOUZ1YlFzQWRmMUxsZ1FlNVI0TVVoaFplMGdHUWRRUlNjdjhSNGR5RDlDaklpNW8xVktMTkxmWDh0OW1UM29ZQ0p0Y21EOHNzbUFSZkdzMXFSTjkxWkF3M2FINXo0UnVVTUNRcDd2UUt3Ql9MUk5UUVVwSmZSdDktUnVNYk8zRFZjeUZhZlpKZ2Y4QlZVX0NIS3FVeG1pb253dzdlU2lsckF3aDE2MlgwNGxNY2wzM3RtcHE0QXh0TzRraV9acEVYbjAyTFlYRDVfUlZRSFN3Q2x0N1JBMUxXVURSNG5tdGJGNVhDLXl2NjEyeHVGczV3RTZEQTFWR0ZmN0t2NTRRc2kwUDM0WjUzaHZVSl93X19KUnEyc281cjlmQ1BDS2J0Y0xfRzFRaG4wYmd1bkhyeGNOQzNIRklNZko0al9WN1JObjNoUmttZlhjYzNub0pZbnNYUDR6aFlBRHAzSFVyYjlpem1xZ3JpTEpDMzNZZUdIbXBGbkFqU1NWbzlfblktS2pzb2t3S3JpckswNDhpaWJBR051YW9ScElTYkVhckozUnhtZGpTZFd3aVFsU184cmdXNjNuQ3lhYXpHQ0p2UlVKWUJTaVpqVUk1eWx4SDAtdUpXWkhRT2Q0SHN6c3huVXNvc0dWanNRb0JhTUdFZW9FQVVMMlJuY0tsZjdHTkhBNlBRWE5YV3I1SG5iMUU0T2tNdDlpbTRYcEc4WDRVaWNVU2JMd2FSY3RyRlA4ZjBUSUlseWlPaVdNRElCWjJURkRyR3FxOXNiQnFQZ1VGZ0pSQXlaTVFSalhmLXFacUN5dmxkR2RFYTdoUXcyTk02c3JSTkJXUE9zRTZZJnNhaT1BTWZsLVlSM0ptQ0o2LUNyYUthZC1sZTBTZ0d2X1gzSjJXRXZwaXMtMU13NEU5bVpMSmFrbGtDcmVsUGUwMHhHdlZjOG9vaVh1bnRpQWNRak51NVBHQmtMQ1lTaTZlYTEwNmdFeXNaZ3dqRHI5MVg3RkRnNldZTmtVTFRVejlBVjBqSWVwQnFyVmRiQTFmZC03S1BrWlI3cjBqSTRjMnNZUkZnalpOaVNJeXhqU2QwRlFwUHItMWRTem12M3NnVWdKbGlKdktKLUpmSE12dWUtdFV6WW1vLTBCS2JDRlJ2YWo2OU5scEFRVGRWc09BclZaNnkxbWVRcHZsR2tGdjVaTk1kZzVzaHVxUklWcnJfaUtPRnllOE1ITVE1ZEFpOXlXTWczY3NvbWJST0g2ZEhzZlhFM2cwRFREdDNLdlkwc044VjVpUWNDMldzNzRPQVJHSDQxcW1za1VpSmlsQSZzaWc9Q2cwQXJLSlN6TGIzVXllckJSbERFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZWN05HNGRncFNvYk95LXlTLXRWT1hWRTFLbklnLWhlcGhtTnpFdnR1SEZUVXRaOUVNZVJKbkhZeXBscEpoNFg2N3JUdGU3MmZhMF81ZElkTmlVY0ZLRlpyaUpuMmhQUVZqSEtkTl9CdE9GaV85MUdTZ2w5QzByenhqTWdEckJ0N1RvNkhOU3YwZnBxanU2YS1Bcnl1dGs3cTdmV1QzU0ZZRDJpZ0RrQ2owQTY2UkhpNEVjY05hWWpqNHkzYmlmdVJCZFZ1MVkxYnJidGYyYUhEWDVDX1gyMTNOVE1qV09OODktWHJYQThWUkZSd3o2V3NWN0lSc2d1SDFPNmYwZmVfZW1OOGRjRUctdkNxS2dxWHhnQhIAGgAgASgAMAQ4ABoeChpDTC1UdnBPanRwUURGV01GUkFnZDFiSTBOQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CshC6xG8Ear-hHOOKkPIP1eXSoQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE2QFP0Ca-XGtaDQFuYsw3nu6aqNlPdoGNrrXnyqDimJ3FqEhNwgY-mDT9bW3cqhOI9f3ehOWkjW_zpX4v_IXjsIPzt4t5SVhWH5NDDjgVvFAThYhf0oa3FZEPSdTYzCgJO4nOgu2TgBpcY3XWx_4_DomNW-2u4__J29cUx2KdjkkWpgTwHwgdx5JWbz-sdvAra7MwfEZZkBaegf-bS8c8qca8ucDgxZMCmUBY0R5B5SnSZjwrFrjzcDyRDLl7Znb8x6SWuWiSPxNer-dqR4xnDbNqi_rZ6kFkLLR0wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-fO9k6O2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI9Zi-k6O2lAMVYwVECB3VsjQ08A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE&num=1&cid=CAQS0QEABaugfV7NG4dgpSobOy-yS-tVOXVE1KnIg-hephmNzEvtuHFTUtZ9EMeRJnHYyplpJh4X67rTte72fa0_5dIdNiUcFKFZriJn2hPQVjHKdN_BtOFi_91GSgl9C0rzxjMgDrBt7To6HNSv0fpqju6a-Aryutk7q7fWT3SFYD2igDkCj0A66RHi4EccNaYjj4y3bifuRBdVu1Y1brbtf2aHDX5C_X213NTMjWON89-XrXA8VRFRwz6WsV7IRsguH1O6f0fe_emN8dcEG-vCqKgqXxgB&sig=AOD64_359EUxc0hh1Aqqp1PNaYPJ9ZVGmQ&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CshC6xG8Ear-hHOOKkPIP1eXSoQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE2QFP0Ca-XGtaDQFuYsw3nu6aqNlPdoGNrrXnyqDimJ3FqEhNwgY-mDT9bW3cqhOI9f3ehOWkjW_zpX4v_IXjsIPzt4t5SVhWH5NDDjgVvFAThYhf0oa3FZEPSdTYzCgJO4nOgu2TgBpcY3XWx_4_DomNW-2u4__J29cUx2KdjkkWpgTwHwgdx5JWbz-sdvAra7MwfEZZkBaegf-bS8c8qca8ucDgxZMCmUBY0R5B5SnSZjwrFrjzcDyRDLl7Znb8x6SWuWiSPxNer-dqR4xnDbNqi_rZ6kFkLLR0wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-fO9k6O2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI9Zi-k6O2lAMVYwVECB3VsjQ08A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE&num=1&cid=CAQS0QEABaugfV7NG4dgpSobOy-yS-tVOXVE1KnIg-hephmNzEvtuHFTUtZ9EMeRJnHYyplpJh4X67rTte72fa0_5dIdNiUcFKFZriJn2hPQVjHKdN_BtOFi_91GSgl9C0rzxjMgDrBt7To6HNSv0fpqju6a-Aryutk7q7fWT3SFYD2igDkCj0A66RHi4EccNaYjj4y3bifuRBdVu1Y1brbtf2aHDX5C_X213NTMjWON89-XrXA8VRFRwz6WsV7IRsguH1O6f0fe_emN8dcEG-vCqKgqXxgB&sig=AOD64_359EUxc0hh1Aqqp1PNaYPJ9ZVGmQ&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CshC6xG8Ear-hHOOKkPIP1eXSoQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE2QFP0Ca-XGtaDQFuYsw3nu6aqNlPdoGNrrXnyqDimJ3FqEhNwgY-mDT9bW3cqhOI9f3ehOWkjW_zpX4v_IXjsIPzt4t5SVhWH5NDDjgVvFAThYhf0oa3FZEPSdTYzCgJO4nOgu2TgBpcY3XWx_4_DomNW-2u4__J29cUx2KdjkkWpgTwHwgdx5JWbz-sdvAra7MwfEZZkBaegf-bS8c8qca8ucDgxZMCmUBY0R5B5SnSZjwrFrjzcDyRDLl7Znb8x6SWuWiSPxNer-dqR4xnDbNqi_rZ6kFkLLR0wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-fO9k6O2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI9Zi-k6O2lAMVYwVECB3VsjQ08A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE&num=1&cid=CAQS0QEABaugfV7NG4dgpSobOy-yS-tVOXVE1KnIg-hephmNzEvtuHFTUtZ9EMeRJnHYyplpJh4X67rTte72fa0_5dIdNiUcFKFZriJn2hPQVjHKdN_BtOFi_91GSgl9C0rzxjMgDrBt7To6HNSv0fpqju6a-Aryutk7q7fWT3SFYD2igDkCj0A66RHi4EccNaYjj4y3bifuRBdVu1Y1brbtf2aHDX5C_X213NTMjWON89-XrXA8VRFRwz6WsV7IRsguH1O6f0fe_emN8dcEG-vCqKgqXxgB&sig=AOD64_359EUxc0hh1Aqqp1PNaYPJ9ZVGmQ&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE)[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CshC6xG8Ear-hHOOKkPIP1eXSoQOe4crOhgGZyqmZxRXa2R4QASCHifUBYJ3B3oHYBaABnPyY1kLIAQGpAsMG6Hmsw4M-qAMByAPLBKoE2QFP0Ca-XGtaDQFuYsw3nu6aqNlPdoGNrrXnyqDimJ3FqEhNwgY-mDT9bW3cqhOI9f3ehOWkjW_zpX4v_IXjsIPzt4t5SVhWH5NDDjgVvFAThYhf0oa3FZEPSdTYzCgJO4nOgu2TgBpcY3XWx_4_DomNW-2u4__J29cUx2KdjkkWpgTwHwgdx5JWbz-sdvAra7MwfEZZkBaegf-bS8c8qca8ucDgxZMCmUBY0R5B5SnSZjwrFrjzcDyRDLl7Znb8x6SWuWiSPxNer-dqR4xnDbNqi_rZ6kFkLLR0wATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-fO9k6O2lAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMI9Zi-k6O2lAMVYwVECB3VsjQ08A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE&num=1&cid=CAQS0QEABaugfV7NG4dgpSobOy-yS-tVOXVE1KnIg-hephmNzEvtuHFTUtZ9EMeRJnHYyplpJh4X67rTte72fa0_5dIdNiUcFKFZriJn2hPQVjHKdN_BtOFi_91GSgl9C0rzxjMgDrBt7To6HNSv0fpqju6a-Aryutk7q7fWT3SFYD2igDkCj0A66RHi4EccNaYjj4y3bifuRBdVu1Y1brbtf2aHDX5C_X213NTMjWON89-XrXA8VRFRwz6WsV7IRsguH1O6f0fe_emN8dcEG-vCqKgqXxgB&sig=AOD64_359EUxc0hh1Aqqp1PNaYPJ9ZVGmQ&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIv5O-k6O2lAMVYwVECB3VsjQ0EAEYASAAEgLTdfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXxmzWky22EZW-okEEEfB-SmgJJ9XBoYmCeaMZwwOqSFXV39l14mcrJljBr4XO--SHaTBzYXGt92Fst2wP4pwGrUWnzHpo6xuAlDnLbrWqb4-ZE6RqylZv9VYyul2am3LCutVhAKBOhaUFJ8MIA9HX1ZHn2RT4e0IdNWjysDlo8mdDB1ZSv8t8FaVktDgmYYThYfXfQFhU74WLVhEiVYvuAV6gmSUOtH53VEPZEg0QgaBjDCkxOYyBiy9zYnft7RMZ7GmNqYfsTqCS-x1hySHX65cq_xgDWI5g7HGi-_Z3jx6T8hocolFm7JSIg5_mDoIxNjgV79q-CQMr3XhqYI2xMyFsMOjSc9Ipaa-AytLEtw1_a50_U5ImyHyvmYP108Blq8_Q4Ze86JhWyEiRDiRiIH7HKnNBdtnFOjG9rsuxVPpGw2sRS8tIHYGUFrWLM3ntHSW9jH4K9ZIIv91k1r9EnHVXtonAlkkWkFlPA_mQXDLZ9Qx2EAFHxFegiocTXfo6yTdf-hQbpS3pPRwbLAyyNIpdaPTsaVdVXeM2kjV5s5Lle7auKLBVdzSI1_lqzO1BAEWXvT4alGUxqnOWaGox6hHpIaEK5mUbZyJ9xfnyZp6yvBQ0e_8Vl3N1wnuGfWsEC_ID77XK4d4frmLksRzTT9bMKc6tHqt8msCRubfKAUe6Eg-IjL9t9VvXH9N98AEhZBbR1nhxSZUrmRKNLF4nVz6QCunxqnQlhQlghQsfPYvzYfwuuTkG2sBW7a9MqqRUtJdB2TlDR8r25Nmr2sDx-r4oDWIScJJTj7Ovnm12wAvNK08g-I-WouPH8YOWAMMnhRS7_L6ACocZLIjSM2WP72rKcjzM42PrxwCclyJrqPUeKiGLYMuQyjegJhEbIZoSxkPsDsduPeuqusy4lO7mQyX8z33YMWIF0RyanaqKVJALmisd36XQ95ZZfTfTUUnyzmzEpSHu3mfLwRRKaK07vliPDD4n2tx_hNtlFn1u3VDkqhV4LRTnPFYmDZvaBFnweAy751OL3LunrVK9ca-PNGhq3Q_hVB4DFzyXxNVSZKCmVcpzkWpZOVAF68g9aevwPuYXCqClle-u4edzgdQsekaFp_Z7dRYuo1YQ46zHvpkI-5mb0y5c1j-sgkxnUA6BOutGgkjAicp9kZrteVQbHMO39AookcftKpriLbnRFzzC92RhqjdLGS4g1iOQAIF1B8SeeHmQHT8HJfDE-cDBPXZWcAjW2K892rI5Ivx5KPEN7bDWWaO8SEJ_cywkiA7yPY4WYgD5BsSYJAAMBRn6VyTOYBrsBw_TdR_ur15JfEtPoihB5zPtJsS-UC4R8hLj1JVuu-eSQGI2U-6DaAm6uXicVN9I93gvq7LEIB-3_142hF0Gz0WUvBOcLJYSjy2Snb7MpUzke4i9tZn2Iw65WPYCEOX_f2DhEysDV0eff14gEfQslaQNXogEjEgCeMmhbyfbOsTn_ca_kXyYmZ-QUUU9cg4w0hZQtRyggKpbgObxgg4lUAiSttbHssdfyjkdG39GOkyE0piAOr_m74cK6gPVrjQBgWWRIwbdGsR-Z0p_AJIGEq9Xuy2prdyHT_wFXDxE0Dqxkj5Ki1YxEoQ7LQugviMnEhAeEgEoEnc1LEStq8mtBEdg-WKXsYo7RmTNb8RbbG4w-ul-wDm3zkrVEuaUAINBIglNHM47Ul8ggcDQlL4XXsOK6ulbijH6S_skEcAEBg50oVfbcnuWUP0ojTg1rW77m_Wp9j1YCVMbWSTIngJJz0tq0Ix2sEA4xeuOAp2Lu9dIh1xJzp8oa0_KPzyeuJtzsJTD6etCLkYVYDbniIMhShiaQEhUMAxXJnkSnfDm3EMevZC74Bp-ZK9gS0-0sVVlV3IDpAfkm2RK5dysQL1-lVyEBenccbUWgtu3EVfVPtdnZCZA2LzH9ru9zIFT8xH1vvnjlha1c9hHCFpBeID-mX-Y9D4ENXqxD8J0a7AqFzUOIe_gvKGIXQERSQJ8R5GHPQ6hk43yOHhsu0J_UFCRZPn6RsCP9e1bg1oiF3Y1o8O779jqheLWb9HocNmvKEDY19C8NPpiBs2qoDkTJTorO3i6aczqAsAsAGyXSjJUpdYs3Y-8YXLOaClzhPOSFasozP7N5Lb9S5-TCOasTRVz-2RiELUkFV_bS_KuJ4T6nUhW07W_fVdsw0NN6uYucx5nE58OsB6NtdrHSnwLA_ntHCPgWYZINnCVqjRNtBIgI9c4-v25KjzhqBO_OGVvrTF4GfcxeGNWAc2qz6LmRl6dvTV9H5BRzNpsKh9dVBzfKSRCSONhFVCbv4wDEsL_LHjwyA0FS6zfVeWYEMcAQwkPAgFh8BJDHKBEPXv9C9DRPXIlJLe5uZPXGl3K45CorwrV4QdNcvg_0kZP_e1o1coekOI3o6tgd1A&opi=122715837)

**#include <bsd/libutil.h>**

*struct pidfh **

**pidfile_open** ( *const char *path* , *mode_t mode* , *pid_t *pidptr* );

*int*

**pidfile_write** ( *struct pidfh *pfh* );

*int*

**pidfile_close** ( *struct pidfh *pfh* );

*int*

**pidfile_remove** ( *struct pidfh *pfh* );

: 
  ## Description

The **pidfile** family of functions allows daemons to handle PID files. It uses **[flopen](https://linux.die.net/man/3/flopen)** (3) to lock a pidfile and detect already running daemons.

The **pidfile_open** () function opens (or creates) a file specified by the *path* argument and locks it. If a file can not be locked, a PID of an already running daemon is returned in the *pidptr* argument (if it is not NULL). The function does not write process' PID into the file here, so it can be used before **fork** ()ing and exit with a proper error message when needed. If the *path* argument is NULL, */var/run/* <

```
progname > .pid  filewill be used.
The  pidfile_write () function writes process' PID into a previously openedfile.
The  pidfile_close () function closes a pidfile.  It should be used afterdaemon  fork ()s to start a child process.
The  pidfile_remove () function closes and removes a pidfile.
```

## Return Values

The **pidfile_open** () function returns a valid pointer to a *pidfh* structure on success, or NULL if an error occurs. If an error occurs, *errno* will be set.

The **pidfile_write** (), **pidfile_close** (), and **pidfile_remove** () functions return the value 0 if successful; otherwise the value -1 is returned and the global variable *errno* is set to indicate the error.

## Examples

The following example shows in which order these functions should be used. Note that it is safe to pass NULL to **pidfile_write** (), **pidfile_remove** () and **pidfile_close** () functions.

```
struct pidfh *pfh;
pid_t otherpid, childpid;

pfh = pidfile_open("/var/run/daemon.pid", 0600, &otherpid);
if (pfh == NULL) {
```

: 
  if (errno == EEXIST) {
  
  errx(EXIT_FAILURE, "Daemon already running, pid: %jd.",
  
  (intmax_t)otherpid);
  
  }
  
  /* If we cannot create pidfile from other reasons, only warn. */
  
  warn("Cannot open or create pidfile");

}

if (daemon(0, 0) == -1) {

: 
  warn("Cannot daemonize");
  
  pidfile_remove(pfh);
  
  exit(EXIT_FAILURE);

}

pidfile_write(pfh);

for (;;) {

: 
  /* Do work. */
  
  childpid = fork();
  
  switch (childpid) {
  
  case -1:
  
  syslog(LOG_ERR, "Cannot fork(): %s.", strerror(errno));
  
  break;
  
  case 0:
  
  pidfile_close(pfh);
  
  /* Do child work. */
  
  break;
  
  default:
  
  syslog(LOG_INFO, "Child %jd started.", (intmax_t)childpid);
  
  break;
  
  }

}

pidfile_remove(pfh);  
exit(EXIT_SUCCESS);

## Errors

The **pidfile_open** () function will fail if:

```
[EEXIST]'                   Some process already holds the lock on thegiven pidfile, meaning that a daemon is alreadyrunning.
```

[ENAMETOOLONG]' Specified pidfile's name is too long.

[EINVAL]' Some process already holds the lock on the given pidfile, but PID read from there is invalid.

[EAGAIN]' Some process already holds the lock on the given pidfile, but the file is truncated. Most likely, the existing daemon is writing new PID into the file.

The **pidfile_open** () function may also fail and set *errno* for any errors specified for the **[fstat](https://linux.die.net/man/2/fstat)** (2), **[open](https://linux.die.net/man/2/open)** (2), and **[read](https://linux.die.net/man/2/read)** (2) calls.

The **pidfile_write** () function will fail if:

[EINVAL]' Improper function use. Probably called before **pidfile_open** ().

The **pidfile_write** () function may also fail and set *errno* for any errors specified for the **[fstat](https://linux.die.net/man/2/fstat)** (2), **[ftruncate](https://linux.die.net/man/2/ftruncate)** (2), and **[write](https://linux.die.net/man/2/write)** (2) calls.

The **pidfile_close** () function may fail and set *errno* for any errors specified for the **[close](https://linux.die.net/man/2/close)** (2) and **[fstat](https://linux.die.net/man/2/fstat)** (2) calls.

The **pidfile_remove** () function will fail if:

[EINVAL]' Improper function use. Probably called not from the process which made **pidfile_write** ().

The **pidfile_remove** () function may also fail and set *errno* for any errors specified for the **[close](https://linux.die.net/man/2/close)** (2), **[fstat](https://linux.die.net/man/2/fstat)** (2), **[write](https://linux.die.net/man/2/write)** (2), and **[unlink](https://linux.die.net/man/2/unlink)** (2) system calls and the **[flopen](https://linux.die.net/man/3/flopen)** (3) library function.

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[daemon](https://linux.die.net/man/3/daemon)** (3), **[flopen](https://linux.die.net/man/3/flopen)** (3)

## Authors

The **pidfile** functionality is based on ideas from John-Mark Gurney <[jmg@FreeBSD.org](mailto:jmg@freebsd.org)>.

The code and manual page was written by Pawel Jakub Dawidek <[pjd@FreeBSD.org](mailto:pjd@freebsd.org)>.

BSD October 20, 2008 BSD