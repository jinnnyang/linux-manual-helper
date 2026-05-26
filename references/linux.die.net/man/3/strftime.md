---
title: "strftime(3): format date/time - Linux man page"
source: "https://linux.die.net/man/3/strftime"
---

# strftime(3) - Linux man page

## Name

strftime - format date and time

## Synopsis

```
#include <time.h>

size_t strftime(char *  s  , size_t   max  , const char *  format  ,
                const struct tm *  tm  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNQX2E2WjZ4dFpRREZjMjlmd1FkZFU0YWZnGAEiKgjYEhCcoQEYnM09IJzNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSjdxeiO-f____8BMN3F6I4BOAFAAUgAUAES8wcK5AdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN2aVk5V1UyNEZEMGREbmFaRUMzRV9oQVJrckdsM3FNcEhoOXlaTXplbWJ1OGI0dzM5VUNVclRxR2VEem9ISWpzbHI3RzdKZEJhUkxOSFpHdThZRmxRdGloVmdPMGt3SjYwSWlPWmFOSmhaR3p4b2F1bVFnVHFidVBJZENCV1pXbDVBemtFRm5VbDkwR29sR0VWTmdjWUZKLVZLQU1sekRuZURTQy1hVnB4UG9Lcmh3WFBPSlFUcUlzZEFHY3NIUTVTWS1iYnhvMkhkZl9SV3FvZkJ3TVUmc2FpPUFNZmwtWVJlTGZiUkRPYzFHc1hCeE9KSE9TTnAtM2lkRHY2Mzk5OHkwVUZfYUV5dGFSUXNDUVJ0YzdkVWdBZV9kT0hlNDdUeFluZ2V6M2Q4ZnlHa0dZQkVMaXVwUTl6d1dfSXVkYndxUklaNFFPczEwSlF4Zm4xcFBSeFM3N1FVcC1SVFBNM0c2TXVjbTdhMGhsZnJva2FfMks0ZDMyeDNzcnhMZ055Y0w0YVJQdThHWDlaZ29zWFBFSW9JNmR4N2k4UGZXckdDaUpHUkZKR3AwX0kxamxYa1VSeGVvcTVlX2Q0SVItMHdfU042TUY2OWxnYjRib3UzbDc3eHZfd09EbUlRTW5hZUNzNE5WZXNGbkk3cW8xOWdaczhjR1RreUdiOEM5em1fdExQelVxRy10c2FHdmtablBNN2trRzJRTEhidy1XZG5nbHF2SDFGbU1zTFZXQk9sNTZTcWZWcDN4S0JsMzYyaTV3QSZzaWc9Q2cwQXJLSlN6SVBBX285WG80UEVFQUUmY2lkPUNBUVM2QUVBQmF1Z2ZhbUxhX3RqYkQtQ2ZhWmw5TUIzbVZHNERjXzlhblRTLXVsQnozeEFrV2N0aWprOExERVhUdG9MT0xmQmhCVmpfd2IxLXNmTmFnVW5QQXZLbWJIYlRsYi1FZHFVNk5yWjhNVU84QjZubG0xZmhFMUU4aW0yZkNJVFBPMHo3Sk9aS19NVWRQRUdqXzVWRHZiVDIycG9OOG9aalI5YTRERFc2ZGsyRmRkQ0VReEk1bHlBVWVQN3RneGNYZWF1anpQczNTOVhEMTJuZHp3V2ZqWWxxdjJPZkFzek01dGd5MWx1bVNLQ2RVRFRDLXQ3LUFQVU5mbHp5cWtuLVV3X2pmMXV4YlJGNzlnODdKcUk2TzlObmNqbG1rdmtkS1BrTWR3cHZKT01JX1Q4dzVrby1iZ0NHQUUSABoAIAEoADAEOAAaHgoaQ1BfYTZaNnh0WlFERmMyOWZ3UWRkVTRhZmcQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="en" data-creative-load-listener="">[Text and images  
in seconds](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPo09UvgDav_pJM37_tMP9Zzp8Aedra39hgGBwdLcqRXQroDskAIQASCHifUBYInrxYT0E6ABiMvZninIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0JPQ6xguoOH5_A92nhxyisjiTImUw2oxIfgyl4DYuYf_m4-s3tggOE8ajxezVRG_mH1P2FwKW3GZ6YX9BRG6rxkuXahmJyknX7FJjqL3jMq8LWNptjKtrT0pM0qkl3y4qI7K0STCKPQeFHGVOwSOmuxGoTT1jI452-EEsFsBirRrzX_CC31lrdm9AwyEzw6j6kFRlaa8gOX39fJH8KAc_yElI1Gm8FaFdyeEVC5tR93BYz-fOWwAA50A2cz0blNTKpXrfYppo9f_Gkcp8etD3bmj5sMUYsAEvZ6AtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLvh5Z6xtZQDsQnJcWGTNdjnO4AKAZgLAcgLAaoNAkpQyA0B6g0TCPHi6Z6xtZQDFc29fwQddU4afvANAogOCbAO1a-H-hjYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgOvGQBIKMTg2Mjc3OTY0MhgBshgJEgLoWBgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE&num=1&cid=CAQS6AEABaugfamLa_tjbD-CfaZl9MB3mVG4Dc_9anTS-ulBz3xAkWctijk8LDEXTtoLOLfBhBVj_wb1-sfNagUnPAvKmbHbTlb-EdqU6NrZ8MUO8B6nlm1fhE1E8im2fCITPO0z7JOZK_MUdPEGj_5VDvbT22poN8oZjR9a4DDW6dk2FddCEQxI5lyAUeP7tgxcXeaujzPs3S9XD12ndzwWfjYlqv2OfAszM5tgy1lumSKCdUDTC-t7-APUNflzyqkn-Uw_jf1uxbRF79g87JqI6O9NncjlmkvkdKPkMdwpvJOMI_T8w5ko-bgCGAE&sig=AOD64_3cnjuxh_SYIZX3k_VK9bxxm6AzJw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE)[Turn text and images into 3D models in  
minutes using AI. Fast, easy, and  
accurate results.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPo09UvgDav_pJM37_tMP9Zzp8Aedra39hgGBwdLcqRXQroDskAIQASCHifUBYInrxYT0E6ABiMvZninIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0JPQ6xguoOH5_A92nhxyisjiTImUw2oxIfgyl4DYuYf_m4-s3tggOE8ajxezVRG_mH1P2FwKW3GZ6YX9BRG6rxkuXahmJyknX7FJjqL3jMq8LWNptjKtrT0pM0qkl3y4qI7K0STCKPQeFHGVOwSOmuxGoTT1jI452-EEsFsBirRrzX_CC31lrdm9AwyEzw6j6kFRlaa8gOX39fJH8KAc_yElI1Gm8FaFdyeEVC5tR93BYz-fOWwAA50A2cz0blNTKpXrfYppo9f_Gkcp8etD3bmj5sMUYsAEvZ6AtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLvh5Z6xtZQDsQnJcWGTNdjnO4AKAZgLAcgLAaoNAkpQyA0B6g0TCPHi6Z6xtZQDFc29fwQddU4afvANAogOCbAO1a-H-hjYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgOvGQBIKMTg2Mjc3OTY0MhgBshgJEgLoWBgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE&num=1&cid=CAQS6AEABaugfamLa_tjbD-CfaZl9MB3mVG4Dc_9anTS-ulBz3xAkWctijk8LDEXTtoLOLfBhBVj_wb1-sfNagUnPAvKmbHbTlb-EdqU6NrZ8MUO8B6nlm1fhE1E8im2fCITPO0z7JOZK_MUdPEGj_5VDvbT22poN8oZjR9a4DDW6dk2FddCEQxI5lyAUeP7tgxcXeaujzPs3S9XD12ndzwWfjYlqv2OfAszM5tgy1lumSKCdUDTC-t7-APUNflzyqkn-Uw_jf1uxbRF79g87JqI6O9NncjlmkvkdKPkMdwpvJOMI_T8w5ko-bgCGAE&sig=AOD64_3cnjuxh_SYIZX3k_VK9bxxm6AzJw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPo09UvgDav_pJM37_tMP9Zzp8Aedra39hgGBwdLcqRXQroDskAIQASCHifUBYInrxYT0E6ABiMvZninIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0JPQ6xguoOH5_A92nhxyisjiTImUw2oxIfgyl4DYuYf_m4-s3tggOE8ajxezVRG_mH1P2FwKW3GZ6YX9BRG6rxkuXahmJyknX7FJjqL3jMq8LWNptjKtrT0pM0qkl3y4qI7K0STCKPQeFHGVOwSOmuxGoTT1jI452-EEsFsBirRrzX_CC31lrdm9AwyEzw6j6kFRlaa8gOX39fJH8KAc_yElI1Gm8FaFdyeEVC5tR93BYz-fOWwAA50A2cz0blNTKpXrfYppo9f_Gkcp8etD3bmj5sMUYsAEvZ6AtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLvh5Z6xtZQDsQnJcWGTNdjnO4AKAZgLAcgLAaoNAkpQyA0B6g0TCPHi6Z6xtZQDFc29fwQddU4afvANAogOCbAO1a-H-hjYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgOvGQBIKMTg2Mjc3OTY0MhgBshgJEgLoWBgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE&num=1&cid=CAQS6AEABaugfamLa_tjbD-CfaZl9MB3mVG4Dc_9anTS-ulBz3xAkWctijk8LDEXTtoLOLfBhBVj_wb1-sfNagUnPAvKmbHbTlb-EdqU6NrZ8MUO8B6nlm1fhE1E8im2fCITPO0z7JOZK_MUdPEGj_5VDvbT22poN8oZjR9a4DDW6dk2FddCEQxI5lyAUeP7tgxcXeaujzPs3S9XD12ndzwWfjYlqv2OfAszM5tgy1lumSKCdUDTC-t7-APUNflzyqkn-Uw_jf1uxbRF79g87JqI6O9NncjlmkvkdKPkMdwpvJOMI_T8w5ko-bgCGAE&sig=AOD64_3cnjuxh_SYIZX3k_VK9bxxm6AzJw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE)[Meshy.AI](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CPo09UvgDav_pJM37_tMP9Zzp8Aedra39hgGBwdLcqRXQroDskAIQASCHifUBYInrxYT0E6ABiMvZninIAQGpApe6sBpIv4M-qAMByAPLBKoE1wFP0JPQ6xguoOH5_A92nhxyisjiTImUw2oxIfgyl4DYuYf_m4-s3tggOE8ajxezVRG_mH1P2FwKW3GZ6YX9BRG6rxkuXahmJyknX7FJjqL3jMq8LWNptjKtrT0pM0qkl3y4qI7K0STCKPQeFHGVOwSOmuxGoTT1jI452-EEsFsBirRrzX_CC31lrdm9AwyEzw6j6kFRlaa8gOX39fJH8KAc_yElI1Gm8FaFdyeEVC5tR93BYz-fOWwAA50A2cz0blNTKpXrfYppo9f_Gkcp8etD3bmj5sMUYsAEvZ6AtNcFiAX1y_K0WIAHiIOq_gOoB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WLvh5Z6xtZQDsQnJcWGTNdjnO4AKAZgLAcgLAaoNAkpQyA0B6g0TCPHi6Z6xtZQDFc29fwQddU4afvANAogOCbAO1a-H-hjYEwzQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAgOvGQBIKMTg2Mjc3OTY0MhgBshgJEgLoWBgBIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE&num=1&cid=CAQS6AEABaugfamLa_tjbD-CfaZl9MB3mVG4Dc_9anTS-ulBz3xAkWctijk8LDEXTtoLOLfBhBVj_wb1-sfNagUnPAvKmbHbTlb-EdqU6NrZ8MUO8B6nlm1fhE1E8im2fCITPO0z7JOZK_MUdPEGj_5VDvbT22poN8oZjR9a4DDW6dk2FddCEQxI5lyAUeP7tgxcXeaujzPs3S9XD12ndzwWfjYlqv2OfAszM5tgy1lumSKCdUDTC-t7-APUNflzyqkn-Uw_jf1uxbRF79g87JqI6O9NncjlmkvkdKPkMdwpvJOMI_T8w5ko-bgCGAE&sig=AOD64_3cnjuxh_SYIZX3k_VK9bxxm6AzJw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.meshy.ai/%3Futm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_content%3DROW%26utm_source%3Dgoogle%26utm_medium%3Dcpc%26utm_campaign%3DPerformance-Max-ROW-Traffic%26utm_term%3D%26gad_source%3D5%26gad_campaignid%3D23733249525%26gclid%3DEAIaIQobChMI_9rpnrG1lAMVzb1_BB11Thp-EAEYASAAEgK6o_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU4QpQuShjoeApixnBNkkFXJ5iU3t-wnLjsbY1q3YH6XkhVdPrxCtGKmlQAYUurKNxJ6T0jPxP_flMCfHDIkAIaAAg0QV53BWtZI-fMOvtxlDjyMJw6AKIAbQ9KSp8_qUrs7_wYVgfBKessl3BmnWvtYO0HcRnAm29Rmcc6r4sdT25O-_pjZFXhmAk7jzyVD7DSWHQ3VXlh6Bac3MQKOV1feIwsiVtRdb0QkvNls3nNP28gILOpDQa45_NeJ4Exj-I9I4s6XAAwQnDmz3k3WaauYuvHgUr6NkK-7y9M2MMFP-AWHY7N0z_DoYC7dUKbKBpKxx3NX24iaZ1uJSMWEPYuy5Pa7WX2yc4uK-Evs13L7Vq8DAaq0AngHvATvcaU2bbQ3HmVRM0ZFF5_tV5nZelLWrJltzfMpXNqRoygpIBG9LVsdM85Ox84F4p6-AXnV4ycFYiEEdil63el9mVAlnN27Y8GPgDQ-DAOy1hB0gvGnhXLgN7sR5ZFwxFcrkg3R4nd-AXy0_pj2nTOUMJfnMiR4Rvhhn9ZjDVWbHFP5akd-Rx-GvGZdrZ-IypMNYmNY7hJxxE8ZQXmPP5DBSBb_2usvAEXDezZYOWis3F6nyJ4kgSSyXDbId0tn-WlyX4VZKsALJ3yyQ8S6oZs1ZDWa3lR0MlwHmuCMeYWAkT27MHddE9d6-JsW5XNE1gW4fMXkfLyda1m8ape8yL-gDbu03P2Taw8V0he_cIEOawMozvzK4nX9XtwnIGJd7WG9WpPBsfuDhLhbjjGVfZyWRJvoc0DcfrhBVvmnnb2Xs5uTw5L_06AG-wZxzeJmuzNwFQJsoF6X-LybL4x5i9tGooGIGB8C97chfzJ0vFnncOTuqXOW5L5fEPYKkfTqvI__HdM9J_WdhA2nGhSuNEbe5hq7wmwKcRJCPzfJ-TW6fAMJL07Lk8vZ310Cyv2l01b2Hx1cx8CEQWnHIzIRTf8ZLN0Hp0FuO7obsVVybS_J_87rAtlskTGmnXh70cZDyoJcQ0rdr1ZvgNBbxFXj7E7GdIjMv4s2p-26KzDsz9Z8kV3m_50cy4wNJE6LeiJ19DewWG4X_nXVPtHt0Ng-T1Fe9IfM6PU2FmOEjeIdO2-SbYHOHqdmrNe2cxriVOKPJswbEuGdNOXzDQmvwPpq0F5sYqwc6rQtBYDAzn-hZk57exD_5nhNgEE9C9BIylnEw3ggPzCW8kteyiadWtNKq9jGYUZ38RskMi5iXEUujd4T4VTRD3AhnyfayGtaASMJBLoVcCCNFBe9wfS_xkGBcG3YiflLYF2XRadu9z_lD_k79-BVbf3Dq99BxTb_VdzJYBoeQtpvLQAGHl6wimBOyusyGKvkMNHMbLQk7niuPIYNhNBV2MsxlL-3blTNuXb4SeMAApT-1YzDkzzflcnL83SihgWBWG-4HyWq0Camyn4qsHv3g5TVDBwk-gWATmepsjceg1XhnrRYfOGmV3s2W919t230wW1d5R9mukpgJLLekn4bhcntAHtftHrdHAfJgYsIshfLv40-L94WZNRj2ZcU9GyuPgiHTk0MOcepz9hAiWBggEjb5cJc0VbefP4NcVeDtRUjunLVEgPckkA_50hJ7Epue4dQCnTNw1B6OJCX7WlixDKCi77sHqaJkkv1q01OuWleUmXEVkakE_h-JCr_PBilJZYw_EfOndNvhUsVIny02sYp5nTkl6ci-NoWbCzYUc_RJ1wKh6SLBLqCbLvNl_fgWXv3blU4gIaJ1yAXG4t1F__emBYqJfr5nCU6RIvxrPPBpvKG_fq94fhDIGZUUgckcetCKEw9rDDqoXorJzpZ9Pap6QATt2_cqW8WLmwG3MF8OxNOhJPF_hpe2xbcRmAhvzRpsVm3msSJg1BF7_xLjH8xauzWr7UguTNRssUoHZkH8x7G1fibqYR8St27C5l3E47Mjg4NdR1VkWWD54XDSTSMwMQ6xnlRYOEbvhDKCL1lkl0tbuRMF5oVxQllwIGaOKMHVT8A1Zp9C3KnQ_ZJukfzCL0s6lyq8oJiuSZtG_zFqQPPaogxaN32lDYKmww483TmffRD0Rf2xrOwo8nwrruF4qaljXkI9VrwywcEZRke7qy82pGtWElB-AR21IFrLd2oNIMPGTHw7wod8iK0cP3a7q2FM3k97EZLfr70RQqW2_RFmNFTjnUHSVaKkRXhmLlh_bmPwEBXdsCMzAtQ7Eb7OVcXGwpnKkXeZkx-H172SYpn25vOAtLEXKsW-PdV5bF4e3mIoWRAMai_V3T6lpWTpzhhrWT5-F13t3RTVU5rWH5UfX8PTNbq3S73FOwOYb9l0Q3G-1xKXsddL-j5tfNsMd0CSYv53T_DUTvoByBa3Uvv00mDDhTBXY9glziMj-t6NPsaeYxxSDOogXCfXxTZrEkIb34SGjtmG_7ipXs5F0RiRNIeoWJ-rZ1jakosGM_G06Ujx9Nsb4EG9Snlg&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRlMab1ttQF9uVT_vCHCvjP2qPKUD-8XPOstB6w67P4b5xsN9DunyCjbo3sV_ntSl5ONTfRxT6BAd1cIKUtZpHyemVsYw)

The **strftime** () function formats the broken-down time *tm* according to the format specification *format* and places the result in the character array *s* of size *max* .

The format specification is a null-terminated string and may contain special character sequences called *conversion specifications* , each of which is introduced by a '%' character and terminated by some other character known as a *conversion specifier character* . All other character sequences are *ordinary character sequences* .

The characters of ordinary character sequences (including the null byte) are copied verbatim from *format* to *s* . However, the characters of conversion specifications are replaced as follows:

**%a**

The abbreviated weekday name according to the current locale.

**%A**

The full weekday name according to the current locale.

**%b**

The abbreviated month name according to the current locale.

**%B**

The full month name according to the current locale.

**%c**

The preferred date and time representation for the current locale.

**%C**

The century number (year/100) as a 2-digit integer. (SU)

**%d**

The day of the month as a decimal number (range 01 to 31).

**%D**

Equivalent to **%m/%d/%y** . (Yecch-for Americans only. Americans should note that in other countries **%d/%m/%y** is rather common. This means that in international context this format is ambiguous and should not be used.) (SU)

**%e**

Like **%d** , the day of the month as a decimal number, but a leading zero is replaced by a space. (SU)

**%E**

Modifier: use alternative format, see below. (SU)

**%F**

Equivalent to **%Y-%m-%d** (the ISO 8601 date format). (C99)

**%G**

The ISO 8601 week-based year (see NOTES) with century as a decimal number. The 4-digit year corresponding to the ISO week number (see **%V** ). This has the same format and value as **%Y** , except that if the ISO week number belongs to the previous or next year, that year is used instead. (TZ)

**%g**

Like **%G** , but without century, that is, with a 2-digit year (00-99). (TZ)

**%h**

Equivalent to **%b** . (SU)

**%H**

The hour as a decimal number using a 24-hour clock (range 00 to 23).

**%I**

The hour as a decimal number using a 12-hour clock (range 01 to 12).

**%j**

The day of the year as a decimal number (range 001 to 366).

**%k**

The hour (24-hour clock) as a decimal number (range 0 to 23); single digits are preceded by a blank. (See also **%H** .) (TZ)

**%l**

The hour (12-hour clock) as a decimal number (range 1 to 12); single digits are preceded by a blank. (See also **%I** .) (TZ)

**%m**

The month as a decimal number (range 01 to 12).

**%M**

The minute as a decimal number (range 00 to 59).

**%n**

A newline character. (SU)

**%O**

Modifier: use alternative format, see below. (SU)

**%p**

Either "AM" or "PM" according to the given time value, or the corresponding strings for the current locale. Noon is treated as "PM" and midnight as "AM".

**%P**

Like **%p** but in lowercase: "am" or "pm" or a corresponding string for the current locale. (GNU)

**%r**

The time in a.m. or p.m. notation. In the POSIX locale this is equivalent to **%I:%M:%S %p** . (SU)

**%R**

The time in 24-hour notation ( **%H:%M** ). (SU) For a version including the seconds, see **%T** below.

**%s**

The number of seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). (TZ)

**%S**

The second as a decimal number (range 00 to 60). (The range is up to 60 to allow for occasional leap seconds.)

**%t**

A tab character. (SU)

**%T**

The time in 24-hour notation ( **%H:%M:%S** ). (SU)

**%u**

The day of the week as a decimal, range 1 to 7, Monday being 1. See also **%w** . (SU)

**%U**

The week number of the current year as a decimal number, range 00 to 53, starting with the first Sunday as the first day of week 01. See also **%V** and **%W** .

**%V**

The ISO 8601 week number (see NOTES) of the current year as a decimal number, range 01 to 53, where week 1 is the first week that has at least 4 days in the new year. See also **%U** and **%W** . (SU)

**%w**

The day of the week as a decimal, range 0 to 6, Sunday being 0. See also **%u** .

**%W**

The week number of the current year as a decimal number, range 00 to 53, starting with the first Monday as the first day of week 01.

**%x**

The preferred date representation for the current locale without the time.

**%X**

The preferred time representation for the current locale without the date.

**%y**

The year as a decimal number without a century (range 00 to 99).

**%Y**

The year as a decimal number including the century.

**%z**

The *+hhmm* or *-hhmm* numeric timezone (that is, the hour and minute offset from UTC). (SU)

**%Z**

The timezone or name or abbreviation.

**%+**

The date and time in **[date](https://linux.die.net/man/1/date)** (1) format. (TZ) (Not supported in glibc2.)

**%%**

A literal '%' character.
Some conversion specifications can be modified by preceding the conversion specifier character by the **E** or **O** *modifier* to indicate that an alternative format should be used. If the alternative format or specification does not exist for the current locale, the behavior will be as if the unmodified conversion specification were used. (SU) The Single UNIX Specification mentions **%Ec** , **%EC** , **%Ex** , **%EX** , **%Ey** , **%EY** , **%Od** , **%Oe** , **%OH** , **%OI** , **%Om** , **%OM** , **%OS** , **%Ou** , **%OU** , **%OV** , **%Ow** , **%OW** , **%Oy** , where the effect of the **O** modifier is to use alternative numeric symbols (say, roman numerals), and that of the E modifier is to use a locale-dependent alternative representation.

The broken-down time structure *tm* is defined in *<[time.h](https://linux.die.net/include/time.h)>* . See also **[ctime](https://linux.die.net/man/3/ctime)** (3).

## Return Value

The **strftime** () function returns the number of bytes placed in the array *s* , not including the terminating null byte, provided the string, including the terminating null byte, fits. Otherwise, it returns 0, and the contents of the array is undefined. (This behavior applies since at least libc 4.4.4; very old versions of libc, such as libc 4.4.1, would return *max* if the array was too small.)

Note that the return value 0 does not necessarily indicate an error; for example, in many locales **%p** yields an empty string.

## Environment

The environment variables **TZ** and **LC_TIME** are used.

## Conforming To

SVr4, C89, C99. There are strict inclusions between the set of conversions given in ANSI C (unmarked), those given in the Single UNIX Specification (marked SU), those given in Olson's timezone package (marked TZ), and those given in glibc (marked GNU), except that **%+** is not supported in glibc2. On the other hand glibc2 has several more extensions. POSIX.1 only refers to ANSI C; POSIX.2 describes under **[date](https://linux.die.net/man/1/date)** (1) several extensions that could apply to **strftime** () as well. The **%F** conversion is in C99 and POSIX.1-2001.

In SUSv2, the **%S** specifier allowed a range of 00 to 61, to allow for the theoretical possibility of a minute that included a double leap second (there never has been such a minute).

## Notes

**ISO 8601 week dates**

**%G** , **%g** , and **%V** yield values calculated from the week-based year defined by the ISO 8601 standard. In this system, weeks start on a Monday, and are numbered from 01, for the first week, up to 52 or 53, for the last week. Week 1 is the first week where four or more days fall within the new year (or, synonymously, week 01 is: the first week of the year that contains a Thursday; or, the week that has 4 January in it). When three of fewer days of the first calendar week of the new year fall within that year, then the ISO 8601 week-based system counts those days as part of week 53 of the preceding year. For example, 1 January 2010 is a Friday, meaning that just three days of that calendar week fall in 2010. Thus, the ISO 8601 week-based system considers these days to be part of week 53 ( **%V** ) of the year 2009 ( **%G** ) ; week 01 of ISO 8601 year 2010 starts on Monday, 4 January 2010.

**Glibc notes**

Glibc provides some extensions for conversion specifications. (These extensions are not specified in POSIX.1-2001, but a few other systems provide similar features.) Between the '%' character and the conversion specifier character, an optional *flag* and field *width* may be specified. (These precede the **E** or **O** modifiers, if present.)

The following flag characters are permitted:
**_**

(underscore) Pad a numeric result string with spaces.

**-**

(dash) Do not pad a numeric result string.

**0**

Pad a numeric result string with zeros even if the conversion specifier character uses space-padding by default.

**^**

Convert alphabetic characters in result string to upper case.

**#**

Swap the case of the result string. (This flag only works with certain conversion specifier characters, and of these, it is only really useful with **%Z** .)
An optional decimal width specifier may follow the (possibly absent) flag. If the natural size of the field is smaller than this width, then the result string is padded (on the left) to the specified width.

## Bugs

Some buggy versions of **[gcc](https://linux.die.net/man/1/gcc)** (1) complain about the use of **%c** : *warning: '%c' yields only last 2 digits of year in some locales* . Of course programmers are encouraged to use **%c** , it gives the preferred date and time representation. One meets all kinds of strange obfuscations to circumvent this **[gcc](https://linux.die.net/man/1/gcc)** (1) problem. A relatively clean one is to add an intermediate function

: 
  ```
  size_t
  my_strftime(char *s, size_t max, const char *fmt,
              const struct tm *tm)
  {
      return strftime(s, max, fmt, tm);
  }
  ```

Nowadays, **[gcc](https://linux.die.net/man/1/gcc)** (1) provides the *-Wno-format-y2k* option to prevent the warning, so that the above workaround is no longer required.

## Example

**RFC 2822-compliant date format** (with an English locale for %a and %b)

"%a, %d %b %Y %T %z"
**RFC 822-compliant date format** (with an English locale for %a and %b)
"%a, %d %b %y %T %z"

**Example program**

The program below can be used to experiment with **strftime** ().

Some examples of the result string produced by the glibc implementation of **strftime** () are as follows:
: 
  ```
  $  ./a.out '%m'
   Result string is "11"
  $  ./a.out '%5m'
   Result string is "00011"
  $  ./a.out '%_5m'
   Result string is "   11"
  ```

Here's the program source:

```
#include <time.h>
#include <stdio.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
    char outstr[200];
    time_t t;
    struct tm *tmp;

   t = time(NULL);
    tmp = localtime(&t);
    if (tmp == NULL) {
        perror("localtime");
        exit(EXIT_FAILURE);
    }

   if (strftime(outstr, sizeof(outstr), argv[1], tmp) == 0) {
        fprintf(stderr, "strftime returned 0");
        exit(EXIT_FAILURE);
    }

   printf("Result string is \"%s\"\n", outstr);
    exit(EXIT_SUCCESS);
}
```

## See Also

**[date](https://linux.die.net/man/1/date)** (1), **[time](https://linux.die.net/man/2/time)** (2), **[ctime](https://linux.die.net/man/3/ctime)** (3), **[setlocale](https://linux.die.net/man/3/setlocale)** (3), **[sprintf](https://linux.die.net/man/3/sprintf)** (3), **[strptime](https://linux.die.net/man/3/strptime)** (3)

## Referenced By

**[alevt-date](https://linux.die.net/man/1/alevt-date)** (1), **[bmake](https://linux.die.net/man/1/bmake)** (1), **[cflow](https://linux.die.net/man/3/cflow)** (3), **[cronolog](https://linux.die.net/man/1/cronolog)** (1), **[cronosplit](https://linux.die.net/man/1/cronosplit)** (1), **[cvsgraph.conf](https://linux.die.net/man/5/cvsgraph.conf)** (5), **[dictd](https://linux.die.net/man/8/dictd)** (8), **[dysize](https://linux.die.net/man/3/dysize)** (3), **[efax](https://linux.die.net/man/1/efax)** (1), **[elinks.conf](https://linux.die.net/man/5/elinks.conf)** (5), **[enscript](https://linux.die.net/man/1/enscript)** (1), **[environ](https://linux.die.net/man/7/environ)** (7), **[exiv2](https://linux.die.net/man/1/exiv2)** (1), **[faxcover](https://linux.die.net/man/1/faxcover)** (1), **[find](https://linux.die.net/man/1/find)** (1), **[fluxbox](https://linux.die.net/man/1/fluxbox)** (1), **[gentoo](https://linux.die.net/man/1/gentoo)** (1), **[getdate](https://linux.die.net/man/3/getdate)** (3), **[gltext](https://linux.die.net/man/6/gltext)** (6), **[gpm-root](https://linux.die.net/man/1/gpm-root)** (1), **[greylist.conf](https://linux.die.net/man/5/greylist.conf)** (5), **[html2ps](https://linux.die.net/man/1/html2ps)** (1), **[html2psrc](https://linux.die.net/man/5/html2psrc)** (5), **[i3status](https://linux.die.net/man/1/i3status)** (1), **[inotifywait](https://linux.die.net/man/1/inotifywait)** (1), **[jwm](https://linux.die.net/man/1/jwm)** (1), **[lbdb-fetchaddr](https://linux.die.net/man/1/lbdb-fetchaddr)** (1), **[lcm-logger](https://linux.die.net/man/1/lcm-logger)** (1), **[locale](https://linux.die.net/man/7/locale)** (7), **[localeconv](https://linux.die.net/man/3/localeconv)** (3), **[localtime](https://linux.die.net/man/3/localtime)** (3), **[logrotate](https://linux.die.net/man/8/logrotate)** (8), **[lsof](https://linux.die.net/man/8/lsof)** (8), **[mdb-export](https://linux.die.net/man/1/mdb-export)** (1), **[micqrc](https://linux.die.net/man/5/micqrc)** (5), **[mpage](https://linux.die.net/man/1/mpage)** (1), **[mrtg-reference](https://linux.die.net/man/1/mrtg-reference)** (1), **[mtn](https://linux.die.net/man/1/mtn)** (1), **[muttprint](https://linux.die.net/man/1/muttprint)** (1), **[muttrc](https://linux.die.net/man/5/muttrc)** (5), **[nl_langinfo](https://linux.die.net/man/3/nl_langinfo)** (3), **[nxtvepg](https://linux.die.net/man/1/nxtvepg)** (1), **[perl561delta](https://linux.die.net/man/1/perl561delta)** (1), **[perl56delta](https://linux.die.net/man/1/perl56delta)** (1), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[pmdate](https://linux.die.net/man/1/pmdate)** (1), **[pmdumptext](https://linux.die.net/man/1/pmdumptext)** (1), **[procserv](https://linux.die.net/man/1/procserv)** (1), **[rotatelogs](https://linux.die.net/man/8/rotatelogs)** (8), **[rpm](https://linux.die.net/man/8/rpm)** (8), **[sendfax](https://linux.die.net/man/1/sendfax)** (1), **[sh](https://linux.die.net/man/1/sh)** (1), **[smtp-sink](https://linux.die.net/man/1/smtp-sink)** (1), **[ssi](https://linux.die.net/man/8/ssi)** (8), **[stap](https://linux.die.net/man/1/stap)** (1), **[staprun](https://linux.die.net/man/8/staprun)** (8), **[strongswan.conf](https://linux.die.net/man/5/strongswan.conf)** (5), **[sudoers](https://linux.die.net/man/5/sudoers)** (5), **[tcpdump](https://linux.die.net/man/8/tcpdump)** (8), **[time](https://linux.die.net/man/7/time)** (7), **[tmux](https://linux.die.net/man/1/tmux)** (1), **[ts](https://linux.die.net/man/1/ts)** (1), **[tvtime.xml](https://linux.die.net/man/5/tvtime.xml)** (5), **[upsstats.html](https://linux.die.net/man/5/upsstats.html)** (5), **[voms](https://linux.die.net/man/8/voms)** (8), **[webcam](https://linux.die.net/man/1/webcam)** (1), **[xclock](https://linux.die.net/man/1/xclock)** (1), **[xls2csv](https://linux.die.net/man/1/xls2csv)** (1), **[xplanet](https://linux.die.net/man/1/xplanet)** (1), **[yaz-log](https://linux.die.net/man/7/yaz-log)** (7), **[zshcalsys](https://linux.die.net/man/1/zshcalsys)** (1), **[zshmisc](https://linux.die.net/man/1/zshmisc)** (1), **[zshmodules](https://linux.die.net/man/1/zshmodules)** (1)