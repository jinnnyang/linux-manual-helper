---
title: radiusd(8) - Linux man page
source: "https://linux.die.net/man/8/radiusd"
---

# radiusd(8) - Linux man page

## Name

radiusd - Authentication, Authorization and Accounting server

## Synopsis

**radiusd** [ **-C** ] [ **-d** *config_directory* ] [ **-f** ] [ **-h** ] [ **-i** *ip-address* ] [ **-l** *log_file* ] [ **-m** ] [ **-n** *name* ] [ **-p** *port* ] [ **-s** ] [ **-t** ] [ **-v** ] [ **-x** ] [ **-X** ]

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpMBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0hLX3BlcnNvbl9yZWdpb25fY29kZV80ODRiLmpzb24SGkNLekY4YXEzczVRREZSbEV3Z1VkMWtjTW1BGAEiHwioEhiVqLEEIJWosQQoAjACOAFdzcxMPeoBBAgFEAAortWT4vv_____ATCu1ZPiAzgBQAFIAFABErUHCqYHaHR0cHM6Ly9wYWdlYWQyLmdvb2dsZXN5bmRpY2F0aW9uLmNvbS9wY3MvYWN0aXZldmlldz94YWk9QUtBT2pzdC1ESTBzREhaV1kzY1Yya1RxTUVlOEhoUm1iRFNJeTVwczNyNG16QmlraS1HT0s4NnlRY2NxUXMzNU9QMEZlWlRILWZ6NWlfeEllSUJTZjZkdUVBTzNsRU84aE5mWmozUXVGNEcwZ18ybF9lWDc3YkRNY1dYVFhJUjRQQU8wM0ZjWWc5MnFpSnRnU0xqUXp4OXkySU0wZk5TQnBlRklOSUZaWHhOSWw3UklDSFdTd1pMY21EbWxTc2dpUFJvdXJkR3FiRHRZeVVGaEt5XzZKWGFLMzM4JnNhaT1BTWZsLVlTZkw1QnQzLWZzUU1rTWNLZGRxSDZnM1dsVmg0NEZ1bG1Lbk5MNFB4Si1RbVhsOUxiNWdfTkdTQVlGSTRCNG9GZ0MtNTlhNFBSaUF5bXJNanIzTk1CSmI0bGd1WGtnMDU4dGgtai1LSzVPMFdrdGdjakM4VTYxVWFFYnp0VUE0cy1KZGpZTUxsMUhLVmxUVGx3QWItelJMTkJKSnR4ZEE5SU9KVUFla0h3eDJJYThlSUlYSWxHTlZFNHZIeVhHYnVyNHJ1R3JrUGFEV2YzUjkyRzV5TUFrakZxZUdJSUhxQ3NqV3czeEM3Z2RLYjhjZHVFT25FZ2NDZkdEUDZ6LTdOOXZ2VzVnNWp2Q2tmd1JCWGNLOU14Y0IyQU5UbTA1R015NHRLeG5qdzJyWkZTaDl0TG54Y2RmVHdXYmJBSGFaVHg5YTNoSyZzaWc9Q2cwQXJLSlN6S09SbVZXaVNZTEtFQUUmY2lkPUNBUVMwUUVBQmF1Z2ZkSWNjWkhDTWlVY0Z2Vm1FZ29VMlo2RUZ2bU5RSGZla2JGYzM3d0RkU2RLV1V1b25lMXBPd0lUUlBXRWlhXzA5QXROLUZKeThFNk9nQlFWVGdJQTBtNnVZcGRmWWU1LWdKaDFtOFJDakgtOGVzZEVVVmNhbDJGeUZpOVV1WXNHaUNmeDcxX2NnekhIZjJnaFZQeGdYbzV1Q0NIejVIbjNaRWZqdnJWVl9vdGJVaGlIOExKVmNKdXBUd2lTbzFVY2RJUFhTU3A3alZYR0hLTlhBaEFydGdxU01EWDJaaUdySnRCVXpnWlpJY2RPOWZXdTZGODEtSExzUmhrWXhRMDMwT2VsZTA3Mmp4OWwtRV80MkJnQhIAGgAgASgAMAQ4ABoeChpDS3pGOGFxM3M1UURGUmxFd2dVZDFrY01tQRAF" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square" lang="en" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CHRvPR_ICauyFApmIid4P1o-xwAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWDZAqAB0cDysALIAQmpAgQbgoRwwYM-qAMByAPLBKoE2QFP0CzToaOS1DbKUVvX1CF1dWSR-S17Jl1EYyRuA_r0MIGMevpg0hA6ev2Y7xtfH5vhGSVkqa9P_bU0t19sXnSLyRGGik8zHBQNRlVoISVkyczrEaHBPhxrjN642XeMwfMIlDaLdglw9kx4XgxXuxd6rYEhYT0nWanaCEmblSFfnmTqWHEB7S8m1lYmZUG16WlsVNSu2c1od2CHMAAsBgoa0ewTBUIDX7vA-v5IOQKP9SlgVfA-ArcDCRl21y0rp3UVEwM6aJJEJRanwyR9MZQrOlNearFjSyjfwATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qfxqrezlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkhLyA0B6g0TCLvK8aq3s5QDFRlEwgUd1kcMmPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABghQdBEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE&num=1&cid=CAQS0QEABaugfdIccZHCMiUcFvVmEgoU2Z6EFvmNQHfekbFc37wDdSdKWUuone1pOwITRPWEia_09AtN-FJy8E6OgBQVTgIA0m6uYpdfYe5-gJh1m8RCjH-8esdEUVcal2FyFi9UuYsGiCfx71_cgzHHf2ghVPxgXo5uCCHz5Hn3ZEfjvrVV_otbUhiH8LJVcJupTwiSo1UcdIPXSSp7jVXGHKNXAhArtgqSMDX2ZiGrJtBUzgZZIcdO9fWu6F81-HLsRhkYxQ030Oele072jx9l-E_42BgB&sig=AOD64_2rVVX8LGoBL58UmJf5_HqCnvGjUw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE)[Best hosting panel 2024](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CHRvPR_ICauyFApmIid4P1o-xwAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWDZAqAB0cDysALIAQmpAgQbgoRwwYM-qAMByAPLBKoE2QFP0CzToaOS1DbKUVvX1CF1dWSR-S17Jl1EYyRuA_r0MIGMevpg0hA6ev2Y7xtfH5vhGSVkqa9P_bU0t19sXnSLyRGGik8zHBQNRlVoISVkyczrEaHBPhxrjN642XeMwfMIlDaLdglw9kx4XgxXuxd6rYEhYT0nWanaCEmblSFfnmTqWHEB7S8m1lYmZUG16WlsVNSu2c1od2CHMAAsBgoa0ewTBUIDX7vA-v5IOQKP9SlgVfA-ArcDCRl21y0rp3UVEwM6aJJEJRanwyR9MZQrOlNearFjSyjfwATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qfxqrezlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkhLyA0B6g0TCLvK8aq3s5QDFRlEwgUd1kcMmPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABghQdBEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE&num=1&cid=CAQS0QEABaugfdIccZHCMiUcFvVmEgoU2Z6EFvmNQHfekbFc37wDdSdKWUuone1pOwITRPWEia_09AtN-FJy8E6OgBQVTgIA0m6uYpdfYe5-gJh1m8RCjH-8esdEUVcal2FyFi9UuYsGiCfx71_cgzHHf2ghVPxgXo5uCCHz5Hn3ZEfjvrVV_otbUhiH8LJVcJupTwiSo1UcdIPXSSp7jVXGHKNXAhArtgqSMDX2ZiGrJtBUzgZZIcdO9fWu6F81-HLsRhkYxQ030Oele072jx9l-E_42BgB&sig=AOD64_2rVVX8LGoBL58UmJf5_HqCnvGjUw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE)[aaPanel](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CHRvPR_ICauyFApmIid4P1o-xwAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWDZAqAB0cDysALIAQmpAgQbgoRwwYM-qAMByAPLBKoE2QFP0CzToaOS1DbKUVvX1CF1dWSR-S17Jl1EYyRuA_r0MIGMevpg0hA6ev2Y7xtfH5vhGSVkqa9P_bU0t19sXnSLyRGGik8zHBQNRlVoISVkyczrEaHBPhxrjN642XeMwfMIlDaLdglw9kx4XgxXuxd6rYEhYT0nWanaCEmblSFfnmTqWHEB7S8m1lYmZUG16WlsVNSu2c1od2CHMAAsBgoa0ewTBUIDX7vA-v5IOQKP9SlgVfA-ArcDCRl21y0rp3UVEwM6aJJEJRanwyR9MZQrOlNearFjSyjfwATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qfxqrezlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkhLyA0B6g0TCLvK8aq3s5QDFRlEwgUd1kcMmPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABghQdBEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE&num=1&cid=CAQS0QEABaugfdIccZHCMiUcFvVmEgoU2Z6EFvmNQHfekbFc37wDdSdKWUuone1pOwITRPWEia_09AtN-FJy8E6OgBQVTgIA0m6uYpdfYe5-gJh1m8RCjH-8esdEUVcal2FyFi9UuYsGiCfx71_cgzHHf2ghVPxgXo5uCCHz5Hn3ZEfjvrVV_otbUhiH8LJVcJupTwiSo1UcdIPXSSp7jVXGHKNXAhArtgqSMDX2ZiGrJtBUzgZZIcdO9fWu6F81-HLsRhkYxQ030Oele072jx9l-E_42BgB&sig=AOD64_2rVVX8LGoBL58UmJf5_HqCnvGjUw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE)[Install](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CHRvPR_ICauyFApmIid4P1o-xwAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWDZAqAB0cDysALIAQmpAgQbgoRwwYM-qAMByAPLBKoE2QFP0CzToaOS1DbKUVvX1CF1dWSR-S17Jl1EYyRuA_r0MIGMevpg0hA6ev2Y7xtfH5vhGSVkqa9P_bU0t19sXnSLyRGGik8zHBQNRlVoISVkyczrEaHBPhxrjN642XeMwfMIlDaLdglw9kx4XgxXuxd6rYEhYT0nWanaCEmblSFfnmTqWHEB7S8m1lYmZUG16WlsVNSu2c1od2CHMAAsBgoa0ewTBUIDX7vA-v5IOQKP9SlgVfA-ArcDCRl21y0rp3UVEwM6aJJEJRanwyR9MZQrOlNearFjSyjfwATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qfxqrezlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkhLyA0B6g0TCLvK8aq3s5QDFRlEwgUd1kcMmPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABghQdBEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE&num=1&cid=CAQS0QEABaugfdIccZHCMiUcFvVmEgoU2Z6EFvmNQHfekbFc37wDdSdKWUuone1pOwITRPWEia_09AtN-FJy8E6OgBQVTgIA0m6uYpdfYe5-gJh1m8RCjH-8esdEUVcal2FyFi9UuYsGiCfx71_cgzHHf2ghVPxgXo5uCCHz5Hn3ZEfjvrVV_otbUhiH8LJVcJupTwiSo1UcdIPXSSp7jVXGHKNXAhArtgqSMDX2ZiGrJtBUzgZZIcdO9fWu6F81-HLsRhkYxQ030Oele072jx9l-E_42BgB&sig=AOD64_2rVVX8LGoBL58UmJf5_HqCnvGjUw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CHRvPR_ICauyFApmIid4P1o-xwAmi1oauhgHbquTe_BDAjbcBEAEgh4n1AWDZAqAB0cDysALIAQmpAgQbgoRwwYM-qAMByAPLBKoE2QFP0CzToaOS1DbKUVvX1CF1dWSR-S17Jl1EYyRuA_r0MIGMevpg0hA6ev2Y7xtfH5vhGSVkqa9P_bU0t19sXnSLyRGGik8zHBQNRlVoISVkyczrEaHBPhxrjN642XeMwfMIlDaLdglw9kx4XgxXuxd6rYEhYT0nWanaCEmblSFfnmTqWHEB7S8m1lYmZUG16WlsVNSu2c1od2CHMAAsBgoa0ewTBUIDX7vA-v5IOQKP9SlgVfA-ArcDCRl21y0rp3UVEwM6aJJEJRanwyR9MZQrOlNearFjSyjfwATO-IWl9wKIBY_5neomoAYugAeXv43PAagHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAqgHwsixAtgHANIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY8qfxqrezlAOxCZ25ziazGLHIgAoBigpYaHR0cHM6Ly93d3cuYWFwYW5lbC5jb20vaW5kZXhfdHVpZ3Vhbmcydmlldy5odG1sP2dhZF9zb3VyY2U9NSZnYWRfY2FtcGFpZ25pZD0xMDQyMzMzNjA3OZgLAcgLAeALAYAMAaIMA5ABAaoNAkhLyA0B6g0TCLvK8aq3s5QDFRlEwgUd1kcMmPANAogOCdgTCogUDtAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABghQdBEgoxODYyNzc5NjQyGAGyGAkSAvBZGC4iAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE&num=1&cid=CAQS0QEABaugfdIccZHCMiUcFvVmEgoU2Z6EFvmNQHfekbFc37wDdSdKWUuone1pOwITRPWEia_09AtN-FJy8E6OgBQVTgIA0m6uYpdfYe5-gJh1m8RCjH-8esdEUVcal2FyFi9UuYsGiCfx71_cgzHHf2ghVPxgXo5uCCHz5Hn3ZEfjvrVV_otbUhiH8LJVcJupTwiSo1UcdIPXSSp7jVXGHKNXAhArtgqSMDX2ZiGrJtBUzgZZIcdO9fWu6F81-HLsRhkYxQ030Oele072jx9l-E_42BgB&sig=AOD64_2rVVX8LGoBL58UmJf5_HqCnvGjUw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIrMXxqrezlAMVGUTCBR3WRwyYEAEYASAAEgKft_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXnXUaLK_FFwXvZ-DIfEkhGFHsIhA4-osNRc5MNcqcvSWJs2uoSu-mHiYkPKQnZtR2BprQsMZV7NiiyFisdnhrhuzQdffSaRAQfAZwrY37Zgo6J1W_tB6gLSjifQmB_wkYQceb1BVj0x37gKlBe-Nxhy9M0n-etreN6kn8lMn96XY--i05SAso2N8BPGhImzcdFTUG86x_F0s8D5xeoqNLGCyyoPo7K_7u3E9WEf_-sbEZZplMY47ajCaytCJ07N4VkYkQSc_UjobQnKOBeUXN4qEg1gvtNuu85tRuAQJbvRslEuVX_mYBktcNrKnzlvhqoMB-7dF-BoncX-2FVNz75pC8PaQ72ZTS3MxGzl_BxuI_5I-WPqXhKxa1GqKP6_kZxQWm3OAOF5FvzM10FrRbCQSM31khh1YyMpEi_QC8J0hVAFA1ZsGxPA9IJM-OrecN-pibWdwmKQB8ndrRVmdw4Xsttu01z92fC_9Cfc2bq8is8gv0PMcAgRRO1PKps3Hmc1N4FRgdB9LZYccqeX5JNkL8kSpmEYkdzHaoqFwpWJsffGCNtF0fdfwZLYHgEPoDSKwZV_LLpUZigH8w1PsFrxOf4l9zDsJ_iCX9eHINuncOFlixarW2ii4nxUUPeK4LwUUAmVloAWbMuYNnza6SZlmaWpmQiG38L9p-49UtCMgYdkyvfdqGDRwivPhcgLnxExoIJOUGTteV7zU69rVx1x80_wO1Fe_0m5dvqdwAjYAZhV7dl6VMpqmVHhABZyHEDe2vBBwAeDa49aazq_NTU8V3Q0sdd5v5FJ_agI6HxUz1m5W9-nLpBIjhzdtCO7a0O7M4I8sgoGrLT2mXXulyPfkyjcdGUW5WQDw-VlyU-IC19z8PZwx-iF6nFIk4bNPWtNs7HXf9mTZIABZkLobvc3onlFg51FvBdXXgheDpZBwOnwSbqbFI6UzGVKXNS2OFP6ePyJzrAhA0U58lfcBvg-7TT7QwHjTCPA35le5PE5F9FPBEyfJpw4CwghmKThltJGhy_UCKvjV7Bx7mu-PXv9LgqunEMEEttjyPfim-n8YPsfkMAPkmC1BNUgSRXVnioQrK_O6cCp-Xus99a9oEapL5PlvKjXb-Yl_txZVmu1DheitSCYjNSmOtMc-OZD5a0agxDiP2shsKFIg1dTXXFzcqB8NaKfkyeZcEKMW2lg0UJDgfR8vyVu_wcxrZpxmY8ArGomuBwRBrLqYGhyTDAfTodWChhjrM5K-va8KfmPBicnULiHCrdNoDGjAKPCe1m5i_X3FvlpA9_cw-upsjGzrs4JEIQ1nx8jMCmTriT5QZYtydwPHHWRHEmQ495UswAHYZJAnnlAJEWWp-HOAsJiZwl1yuypl9X2gmdm3hZtqFVTuIJSNw7WURhy4qXwFXUYoU5GZboYcWE7lmN_26cLVmZjlA0fpoQ7EHgfF4YuS3GXIdsbqrW-IJKpNxkD7wnDJcNAQN1GTqzBHRDYBcPY4dKUe6vAUMVgJypGx2-uwyuS6Lr65tsV5Rb2Uu4Hes7hth_aARFIBKDvWdLkibrhFpq5cXv_Qv5rNpzFsR3YU5UTlxu8qZ5WCMSS0BJZKclxoXIElO5QS98Kzr_2bj0-6MVa9wqKFlMX0t3tFF6IfM9gm2JNw2ZFHOQ6Eex4wyMYQC70AhcFo4oMS6ioSexKl0ItzX2-tdSKKeLTki7yrscAJeffPs1fUr4xYI64eAymxJoU0ZJRCShKWIEwloBoSArU5t9aaeJsHlHp0w6CfInNhyM-Q9lD2Z3Nb2TLX2D21N5syH4G5S2ARJu677qETSXfEkR4oUfpdMCBjgsD3p_eVcHk1sFcGfHN1joZ088cI-5T5XvNYj-kXRSmaOevPVP0O7B_43ApDE6o4auzvmztU2WwWDwna0PT-B_APH1qbBvBbQwf6XDA6NpruToDqBhn_FdmksvQKp86goavSJgn9gY5Jk4olCVQoJhVUdfbgmEwVHhqiYhTRz2a7qQCggEuC9VdN1puxq-i5DA7BdmP7G2NqFDG5xeK_3oLxqG4qSj8KDxVYUrV-0_1m1dJLOclT6Nd8cE2mllDWJmBKf3ciKbZSLGJ_HTQNiqKK9Cjt38NsxmX0-0J76QUVxGbDxJgM3eIH8ee28b3aIW5-xcM_Gi7ZZYBMxBzNyEgvc9MoPfzvbWzXBm4mRFxuhu7On9Kop1f0KzpdqyR38JHyAA5xFgUtz-aRfMi8KejCDJFIeS_z5FfXjYyBR0qTz4ppi32WTbZFNlK2G59xRZkg4v4L0vE-OEPXkgRTR7zHj4pVzcLlCNaWJgvLIGcCcmCU9uFJttBPnruMmAnSUMvc3CgkikKarG7oqWe-B44XtIRTVbl2yDIj3OiuTiFxL36ZlAoaze6s06wIMiO3hXCJvF_dHYRFzo3v82By_OUlx4Pn556zTVAzqf5wJrqog1m-FHwDrkmhqDqw3XBV85xpYV71_ZS0QwTURAph19LZwOOVwzUnlPh7lMTOm_gihH5zulH46CKogA0XM9URHNyTw8jNt5l8TXEdPex9ycJNk3oxzkwZ6onc4RLlRjBm_XArFIqKGdo077INzx62sOjoDDEYXfndM1U2LK6IesA2A&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSo8SAoWVV9FxRcBg0igmH0ohsThqLXIehUagKC6Osq8pY5mlkaL5igLq9gBjRIONZ52DAJHlO7FM3ch37qZcIlMPijcg)

FreeRADIUS is a high-performance and highly configurable RADIUS server. It supports many database back-ends such as flat-text files, SQL, LDAP, Perl, Python, etc. It also supports many authentication protocols such as PAP, CHAP, MS-CHAP(v2), HTTP Digest, and EAP (EAP-MD5, EAP-TLS, PEAP, EAP-TTLS, EAP-SIM, etc.).

It also has experimental support for Cisco's VLAN Query Protocol (VMPS) and DHCP.

Please read the DEBUGGING section below. It contains instructions for quickly configuring the server for your local system.

## Options

The following command-line options are accepted by the server.

-C

Check the configuration and exit immediately. If there is a problem reading the configuration, then the server will exit with a non-zero status code. If the configuration appears to be acceptable, then the server will exit with a zero status code.
Note that there are many limitations to this check. Due to the complexities involved in *almost* starting a RADIUS server, these checks are necessarily incomplete. The server can return a zero status code when run with -C, but may still exit with an error when run normally.

See the output of **radiusd -XC** for an informative list of which modules are checked for correct configuration, and which modules are skipped, and therefore not checked.
-d *config directory*
: Defaults to */etc/raddb* . **Radiusd** looks here for its configuration files such as the *dictionary* and the *users* files.

-i *ip-address*
: 
  Defines which IP address that the server uses for sending and receiving packets.
  
  If this command-line option is given, then the "bind_address" and all "listen{}" entries in *radiusd.conf* are ignored.
  
  This option MUST be used in conjunction with "-p".

-f

Do not fork, stay running as a foreground process.

-h

Print usage help information.
-l *log_file*
: Defaults to *${logdir}/radius.log* . **Radiusd** writes it's logging information to this file. If log_file is the string "stdout" logging will be written to stdout.

-m

On SIGINT or SIGQUIT exit cleanly instead of immediately.
-n *name*
: Read *raddb/name.conf* instead of *raddb/radiusd.conf* .

-p *port*
: 
  Normally radiusd listens on the ports specified in */etc/services* (radius and radacct). When this option is given, radiusd listens on the specified port for authentication requests and on the specified port +1 for accounting requests.
  
  If this command-line option is given, then the "port" directive in *radiusd.conf* is ignored.
  
  This option MUST be used in conjunction with "-i".

-s

Run in "single server" mode. The server normally runs with multiple threads and/or processes, which can lower its response time to requests. Some systems have issues with threading, however, so running in "single server" mode may help to address those issues. In single server mode, the server will also not "daemonize" (auto-background) itself.

-t

Do not spawn threads.

-v

Print server version information and exit.

-X

Debugging mode. Equivalent to "-sfxx -l stdout". When trying to understand how the server works, ALWAYS run it with "radiusd -X".

-x

Finer-grained debug mode. In this mode the server will print details of every request on it's **stdout** output. You can specify this option multiple times (-x -x or -xx) to get more detailed output.

## Debugging

The server can be difficult to configure correctly in systems with complex requirements. We STRONGLY RECOMMEND proceeding via the following steps:

1) Always run the server in debugging mode ( **radiusd -X** ). We cannot emphasize this enough. If you are not running the server in debugging mode, you *will not* be able to see what is doing, and you *will not* be able to correct any problems.

2) Change as little as possible in the default configuration files. The server contains a decade of experience with protocols, databases, and different systems. Its default configuration is designed to work almost everywhere, and to do almost everything.

3) Make small changes to the configuration files, while testing each change as you make it. If the change works, save a copy of the configuration, and make another change. If the change doesn't work, debug it, and try to understand why it doesn't work.

If you begin by making large changes to the server configuration, it will never work, and you will never be able to debug it.

4) If you need to add a connection to a database FOO (e.g. LDAP or SQL), then:

a) Edit raddb/modules/foo  
This file contains the default configuration for the module. It contains comments describing what can be configured, and what those configuration entries mean.  
b) Edit raddb/sites-available/default  
This file contains the default policy for the server. e.g. "enable CHAP, MS-CHAP, and EAP authentication". Look in this file for all references to your module "foo". Read the comments, and remove the leading hash '#' from the lines referencing the module. This enables the module.  
c) Edit raddb/sites-available/inner-tunnel  
This file contains the default policy for the "tunneled" portion of certain EAP methods. Perform the same kind of edits as above, for the "default" file.. If you are not using EAP (802.1X), then this step can be skipped.  
d) Start the server in debugging mode ( **radiusd -X** ), and start testing.
5) Ask questions on the mailing list ([freeradius-users@lists.freeradius.org](mailto:freeradius-users@lists.freeradius.org)). When asking questions, include the output from debugging mode ( **radiusd -X** ). This information will allow people to help you. If you do not include it, the first response to your message will be "post the output of debug mode".

Ask questions earlier, rather than later. If you cannot solve a problem in a day, ask a question on the mailing list. Most questions have been seen before, and can be answered quickly.

## Background

**RADIUS** is a protocol spoken between an access server, typically a device connected to several modems or ISDN lines, and a **radius** server. When a user connects to the access server, (s)he is asked for a loginname and a password. This information is then sent to the **radius** server. The server replies with "access denied", or "access OK". In the latter case login information is sent along, such as the IP address in the case of a PPP connection.

The access server also sends login and logout records to the **radius** server so accounting can be done. These records are kept for each terminal server seperately in a file called **detail** , and in the *wtmp* compatible logfile **/var/log/radwtmp** .

## Configuration

**Radiusd** uses a number of configuration files. Each file has it's own manpage describing the format of the file. These files are:

radiusd.conf
: The main configuration file, which sets the administrator-controlled items.

dictionary
: This file is usually static. It defines all the possible RADIUS attributes used in the other configuration files. You don't have to modify it. It includes other dictionary files in the same directory.

hints

Defines certain hints to the radius server based on the users's loginname or other attributes sent by the access server. It also provides for mapping user names (such as Pusername -> username). This provides the functionality that the *Livingston 2.0* server has as "Prefix" and "Suffix" support in the *users* file, but is more general. Ofcourse the Livingston way of doing things is also supported, and you can even use both at the same time (within certain limits).
huntgroups
: Defines the huntgroups that you have, and makes it possible to restrict access to certain huntgroups to certain (groups of) users.

users

Here the users are defined. On a typical setup, this file mainly contains DEFAULT entries to process the different types of logins, based on hints from the hints file. Authentication is then based on the contents of the UNIX */etc/passwd* file. However it is also possible to define all users, and their passwords, in this file.

## See Also

**[radiusd.conf](https://linux.die.net/man/5/radiusd.conf)** (5), **[users](https://linux.die.net/man/5/users)** (5), **huntgroups** (5), **hints** (5), **[dictionary](https://linux.die.net/man/5/dictionary)** (5).

## Author

The FreeRADIUS Server Project ([http://www.freeradius.org](http://www.freeradius.org/))

## Referenced By

**[acct_users](https://linux.die.net/man/5/acct_users)** (5), **[checkrad](https://linux.die.net/man/5/checkrad)** (5), **[clients](https://linux.die.net/man/5/clients)** (5), **[clients.conf](https://linux.die.net/man/5/clients.conf)** (5), **[naslist](https://linux.die.net/man/5/naslist)** (5), **[radclient](https://linux.die.net/man/1/radclient)** (1), **[radconf2xml](https://linux.die.net/man/8/radconf2xml)** (8), **[radcrypt](https://linux.die.net/man/8/radcrypt)** (8), **[radiusd_selinux](https://linux.die.net/man/8/radiusd_selinux)** (8), **[radlast](https://linux.die.net/man/1/radlast)** (1), **[radrelay](https://linux.die.net/man/8/radrelay)** (8), **[radrelay.conf](https://linux.die.net/man/5/radrelay.conf)** (5), **[radsniff](https://linux.die.net/man/8/radsniff)** (8), **[radtest](https://linux.die.net/man/1/radtest)** (1), **[radwatch](https://linux.die.net/man/8/radwatch)** (8), **[radwho](https://linux.die.net/man/1/radwho)** (1), **[radzap](https://linux.die.net/man/1/radzap)** (1), **[rlm_acct_unique](https://linux.die.net/man/5/rlm_acct_unique)** (5), **[rlm_always](https://linux.die.net/man/5/rlm_always)** (5), **[rlm_attr_filter](https://linux.die.net/man/5/rlm_attr_filter)** (5), **[rlm_attr_rewrite](https://linux.die.net/man/5/rlm_attr_rewrite)** (5), **[rlm_chap](https://linux.die.net/man/5/rlm_chap)** (5), **[rlm_counter](https://linux.die.net/man/5/rlm_counter)** (5), **[rlm_dbm_cat](https://linux.die.net/man/8/rlm_dbm_cat)** (8), **[rlm_dbm_parser](https://linux.die.net/man/8/rlm_dbm_parser)** (8), **[rlm_detail](https://linux.die.net/man/5/rlm_detail)** (5), **[rlm_expr](https://linux.die.net/man/5/rlm_expr)** (5), **[rlm_files](https://linux.die.net/man/5/rlm_files)** (5), **[rlm_ippool_tool](https://linux.die.net/man/8/rlm_ippool_tool)** (8), **[rlm_mschap](https://linux.die.net/man/5/rlm_mschap)** (5), **[rlm_pap](https://linux.die.net/man/5/rlm_pap)** (5), **[rlm_passwd](https://linux.die.net/man/5/rlm_passwd)** (5), **[rlm_policy](https://linux.die.net/man/5/rlm_policy)** (5), **[rlm_realm](https://linux.die.net/man/5/rlm_realm)** (5), **[rlm_sql](https://linux.die.net/man/5/rlm_sql)** (5), **[rlm_sql_log](https://linux.die.net/man/5/rlm_sql_log)** (5), **[rlm_unix](https://linux.die.net/man/5/rlm_unix)** (5), **[smbencrypt](https://linux.die.net/man/1/smbencrypt)** (1)