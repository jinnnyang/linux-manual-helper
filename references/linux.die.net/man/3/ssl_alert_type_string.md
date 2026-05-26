---
title: ssl_alert_type_string(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_alert_type_string"
---

# ssl_alert_type_string(3) - Linux man page

## Name

SSL_alert_type_string, SSL_alert_type_string_long, SSL_alert_desc_string, SSL_alert_desc_string_long - get textual description of alert information

## Synopsis

```
#include <openssl/ssl.h>

const char *SSL_alert_type_string(int value);
const char *SSL_alert_type_string_long(int value);

const char *SSL_alert_desc_string(int value);
const char *SSL_alert_desc_string_long(int value);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpgBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJbmI4TG1QdHBRREZXRmVDQVFkUzVjVE53GAEiJAjsEBDVnQEYp6A9IPaHqQQoAjACOAFdzcxMPeoBBghkGB4gCiiWtP71-_____8BMJa0_vUDOAFAAUgAUAEShxEK-BBodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanN1LU1lOWhyenF6TmRwTndIS3ZzVmlZcXNZM0V4UHRJWDYtMXhFQmlZV1Yyb05nODA3enFiYl9ZNS1hVl80anRtbmJyRWRoM0x4c0JDUk5ERUVXdzZkQ2FSVjY0dnRFRU4wZ1M0Z2d4NXFMLWFGaWhMaWVXbmY2ajh3U0tvd291bzh4bndObnIySEtSNkNKR2x6cmxHNzJPUXVVX2F2eDhoeWxwc0EzNk5WNHBxaXhRaTlHSHhsT0Y2dXlfZXlZRlJlZVZyVDVnczRGNGpZWVZQTmhoQ3E1UXlSYmNTOHg0TGlMcjJNQWhJZ3JYQ3QwdVBjSVczeWRaNXp3UkV6ZW5EODFNYUx0NTJoczFOakhJTFdLaWNBTWxHeVVqRFU5a19xZGFUaGQ0OFdUODhZUXBFM2dSMDhEb21Md0gwYWZ1b0J4WFdsTGl5UUxNRFl4OW1HNl9IYzkzQ0FJdUYwSTZqSTFoLXpRQWZHYk8xbzhBR0s2cjYzV0M0OGwwWUdoNmx6YUZBOHF3UVpkNE4zTzFjbDVnVzBKWnBKOWpFWFlTT201NkVaM1lNUmZhZ2V6bTRUZjcySkFycS01aFJNVXZudFZ3NXlfYnFCSFhaSm5wU2RDZlNRV2d0endfN3hld2IxWXBOdm81MkFsRGV0MnZYT1hJb1ZwbVd0cFRUSkJRNGwwNE5LOXk3TWtnSUswcGNRYlVVRllCaG1ucmRfNWQwWVR6akdqT2duODBObmtpQXp5RTVwU29QSVVwTnhBd3ltUkNCYV85S1p0LTRlZndKUy03dng1RFRLS3pUNWFZdEpIcXhEbUtTMzNtMGZXSnFleHZiR2hnWFZualBXMFRoSVVseEVKSTRQeTdFZVh1ZFBReXNxZlQ0dlpwQjRpUHdiaUxLVkFFSjZLajhlZjBuSU9tQXpacUtUSGZLT3dUVXhoUWVzVThydXgzcW11cVJUYlBzX1FDT1NZYUg4WTZPNFJRY3ZzaTNzLWJSMWEyY1QxT0pMZHQxUFc4V1N6ZHdJY2ViNjRTUG9OcVVNRURzaTQ5bUswQlJQTGVBRVA1N3V2eWpLQ1VkR1gzYnZONzVMdGxZX3N4LWY2ZVNqS1ZUR05MdjNLZ1lFOXhoZHFnTXhGSnoxTEF1by12TmRCa2J4VnhuRWVFTUNNVU9IemNVT3FRWGJEVW1HY0ZTcmg0XzZiWnRVdnpzV3lmOTJzODJSMU1nalhoVTU0VGVxbHNVa2R5aHgyaUFuaVlEalo4TUVRNDhMbjlLM2dlck9ZUVJaNGpBWmpuWGZuMXdvd2Mzb2NBNnV1UXdrZXRhVW5mc0RNTEZmOGFvVWxZZEVONjd6RVNyd0lUMURjcDMtNTJEYlhndE1hdGJ4cmJTaXJ5ZG5uX0xXRG9MRU1jLWljTE53T04yT2MxMXpNbkhXalExcGhaX1ZxWE1sdnRhdzFmZUtIc1BCb2Q1T0dJdVgtQkF6Zklfc0wzVjBNekd1LTEwNUFzRkZtaDdvQ0Z5ZnpCLXZLYlZNaFhtNkdNMmc2VW9Ic0hralA2ZjlCYVV5c2xFR2c2OW1XOWxrZ09DQ01fOUVWdjJqR1E1WmwtRFJ2ajFwV0lwbjQtcktXaFlQejVmVWZNMGI5elhoN0FSMzNuZGdrcV9va1M3bVJYM0NWM2Z3X0xVUnI1eFF0b2ljSmdWVVhydF9RZkJpRHRhN2ZCR0pIajFLUkw1SE52TXNsV2xLYTFDaUlCanU2WnZnNEZ3R2kyU29zYjVPM2Rqa3hncHNObl91cU8yVmMxTmdrdHJST3dHZmsydEIwZ3B0ZnZLNVJ0WnpuNFZFLW52ZDJFd3dSdW9OSm9tT2tpM3VYeHhqRlhKcXRPZWNmbXF0Q1dobDhjOXFQNjBiZTVNZVB2YkRGJnNhaT1BTWZsLVlTdXp0MjhtNGI4ck0xTFNaZnlaQ3Y2LUJQX3h3eFRPMkNtLXBmWktrOThzMzBXeWZnWmRHV3FtYk11aVVyRzlJak5wOWF4Y2hGV3BtMktaN1ZtTURfYVNTbGJwc3I5S0tLVkdIalg3ZDNCcllMVlVxVWdBOHZZcU1SM28xMGZ3UkhTWFhtRTduYXlYWDdkc1lONzBLd3JfcjNVcnFERW5Dc2hwR0dyN1UxTkJmMi0ySnB1WUJtQm90YlBVaEtuWl80dWMtSU1vVHNOcGFfZHpHQ194OEw1OGFHUTlUdG0zS1cxanVtenRqWlIzOXZraTFNSktLcnRENjBRR0tjdlFia2tPYmhxSWh5Z1RlV1pHdHp5cUNPN3VZbk5SY3BQaU5jbDN5NExpcWhvMnZwZEpRa3QxT0VpejdKc1lNSlZVYTBGUHdmQnhtaXZkbE1WUVRVWURtQjczalUmc2lnPUNnMEFyS0pTekx3NElIQ253TU1BRUFFJmNpZD1DQVFTMGdFQUJhdWdmYXB1RVBDZzVVNnI5SVB6SFVkWjk1bWd2ZGVmMzN4d2FLaS1sVC1MNlNDbEtodXNMb2dIbnA4Ni0tTERSdHpzaFN1cGdUbzh1ZG5pSTBDbHZya0N0RkFiOFQ2bm1BMnN5b2doRERqYjBudWxPanBpbTRnMHh3czV6TGp1b2c5YlFfSFE3cVg1aHBSd0ZpSEFDZFFrTlhFcGFvUS0tRFVOTV9FaDJjaE9jSGJfbjN1V3ZxcXdZVTJraEtOSFJHUGlINVM3RzkzdmZnYVJpNVJWcmJxanN2TzJMQ0M2bndLaWFJaW5ybE03Y013VjFfWUN5U0lqTHpnLXZ6TXZCbnNGb1BMaUd2ZDktSERKWWc3MzJfSVlBURIAGgAgASgAMAQ4ABoeChpDSW5iOExtUHRwUURGV0ZlQ0FRZFM1Y1ROdxAF" data-ifc="[[["10,10,10,10",null,null,2]]]" id="square191" lang="zh-cn" data-creative-load-listener="">[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEBT2HFsEaondEOG8odAPy67OuAOe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTrAU_Q9BvqpgAO1--18efq76BRmlY87HmDxrkh_IH1lzfzLonVikHA6C8vJOrc20IZ9NLkXzIzlfD6_K2BsPqv0ha9lfx57WswIzKPqpZ8fjqeaZJXrnEHVFjZ8K2Dw7sGqj_gqCSlufPtQGRGB5QzOXumLO-hbLgaiHfBdzeOkfWiSfxDWHYqKv6L4-7ZWHS1EY6rAvPrF1o0WJlVEjXrfBpGWfX-yi7MWhO-kdiz8GIFafYizbaAX7I74jB87tXRBs9uHGisOkHqd00Iv1tetd2ACK2vT1U7I4Hzxc9Z9Ey4skHlZWpvNKcU-LzABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliPwvC5j7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwix4PC5j7aUAxVhXggEHUuXEzfwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE&num=1&cid=CAQS0gEABaugfapuEPCg5U6r9IPzHUdZ95mgvdef33xwaKi-lT-L6SClKhusLogHnp86--LDRtzshSupgTo8udniI0ClvrkCtFAb8T6nmA2syoghDDjb0nulOjpim4g0xws5zLjuog9bQ_HQ7qX5hpRwFiHACdQkNXEpaoQ--DUNM_Eh2chOcHb_n3uWvqqwYU2khKNHRGPiH5S7G93vfgaRi5RVrbqjsvO2LCC6nwKiaIinrlM7cMwV1_YCySIjLzg-vzMvBnsFoPLiGvd9-HDJYg732_IYAQ&sig=AOD64_0SQ-YlFC7wF92QAetYlvzcmEelNw&client=ca-pub-5823754184406795&rf=1&nb=9&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE)[OpenClaw一键部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEBT2HFsEaondEOG8odAPy67OuAOe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTrAU_Q9BvqpgAO1--18efq76BRmlY87HmDxrkh_IH1lzfzLonVikHA6C8vJOrc20IZ9NLkXzIzlfD6_K2BsPqv0ha9lfx57WswIzKPqpZ8fjqeaZJXrnEHVFjZ8K2Dw7sGqj_gqCSlufPtQGRGB5QzOXumLO-hbLgaiHfBdzeOkfWiSfxDWHYqKv6L4-7ZWHS1EY6rAvPrF1o0WJlVEjXrfBpGWfX-yi7MWhO-kdiz8GIFafYizbaAX7I74jB87tXRBs9uHGisOkHqd00Iv1tetd2ACK2vT1U7I4Hzxc9Z9Ey4skHlZWpvNKcU-LzABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliPwvC5j7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwix4PC5j7aUAxVhXggEHUuXEzfwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE&num=1&cid=CAQS0gEABaugfapuEPCg5U6r9IPzHUdZ95mgvdef33xwaKi-lT-L6SClKhusLogHnp86--LDRtzshSupgTo8udniI0ClvrkCtFAb8T6nmA2syoghDDjb0nulOjpim4g0xws5zLjuog9bQ_HQ7qX5hpRwFiHACdQkNXEpaoQ--DUNM_Eh2chOcHb_n3uWvqqwYU2khKNHRGPiH5S7G93vfgaRi5RVrbqjsvO2LCC6nwKiaIinrlM7cMwV1_YCySIjLzg-vzMvBnsFoPLiGvd9-HDJYg732_IYAQ&sig=AOD64_0SQ-YlFC7wF92QAetYlvzcmEelNw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEBT2HFsEaondEOG8odAPy67OuAOe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTrAU_Q9BvqpgAO1--18efq76BRmlY87HmDxrkh_IH1lzfzLonVikHA6C8vJOrc20IZ9NLkXzIzlfD6_K2BsPqv0ha9lfx57WswIzKPqpZ8fjqeaZJXrnEHVFjZ8K2Dw7sGqj_gqCSlufPtQGRGB5QzOXumLO-hbLgaiHfBdzeOkfWiSfxDWHYqKv6L4-7ZWHS1EY6rAvPrF1o0WJlVEjXrfBpGWfX-yi7MWhO-kdiz8GIFafYizbaAX7I74jB87tXRBs9uHGisOkHqd00Iv1tetd2ACK2vT1U7I4Hzxc9Z9Ey4skHlZWpvNKcU-LzABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliPwvC5j7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwix4PC5j7aUAxVhXggEHUuXEzfwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE&num=1&cid=CAQS0gEABaugfapuEPCg5U6r9IPzHUdZ95mgvdef33xwaKi-lT-L6SClKhusLogHnp86--LDRtzshSupgTo8udniI0ClvrkCtFAb8T6nmA2syoghDDjb0nulOjpim4g0xws5zLjuog9bQ_HQ7qX5hpRwFiHACdQkNXEpaoQ--DUNM_Eh2chOcHb_n3uWvqqwYU2khKNHRGPiH5S7G93vfgaRi5RVrbqjsvO2LCC6nwKiaIinrlM7cMwV1_YCySIjLzg-vzMvBnsFoPLiGvd9-HDJYg732_IYAQ&sig=AOD64_0SQ-YlFC7wF92QAetYlvzcmEelNw&client=ca-pub-5823754184406795&rf=1&nb=19&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE)[上天翼云息壤,快速部署安全隔离版  
OpenClaw,独立隔离运行环境,守住  
数据安全底线.](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEBT2HFsEaondEOG8odAPy67OuAOe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTrAU_Q9BvqpgAO1--18efq76BRmlY87HmDxrkh_IH1lzfzLonVikHA6C8vJOrc20IZ9NLkXzIzlfD6_K2BsPqv0ha9lfx57WswIzKPqpZ8fjqeaZJXrnEHVFjZ8K2Dw7sGqj_gqCSlufPtQGRGB5QzOXumLO-hbLgaiHfBdzeOkfWiSfxDWHYqKv6L4-7ZWHS1EY6rAvPrF1o0WJlVEjXrfBpGWfX-yi7MWhO-kdiz8GIFafYizbaAX7I74jB87tXRBs9uHGisOkHqd00Iv1tetd2ACK2vT1U7I4Hzxc9Z9Ey4skHlZWpvNKcU-LzABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliPwvC5j7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwix4PC5j7aUAxVhXggEHUuXEzfwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE&num=1&cid=CAQS0gEABaugfapuEPCg5U6r9IPzHUdZ95mgvdef33xwaKi-lT-L6SClKhusLogHnp86--LDRtzshSupgTo8udniI0ClvrkCtFAb8T6nmA2syoghDDjb0nulOjpim4g0xws5zLjuog9bQ_HQ7qX5hpRwFiHACdQkNXEpaoQ--DUNM_Eh2chOcHb_n3uWvqqwYU2khKNHRGPiH5S7G93vfgaRi5RVrbqjsvO2LCC6nwKiaIinrlM7cMwV1_YCySIjLzg-vzMvBnsFoPLiGvd9-HDJYg732_IYAQ&sig=AOD64_0SQ-YlFC7wF92QAetYlvzcmEelNw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CEBT2HFsEaondEOG8odAPy67OuAOe4crOhgGZyqmZxRXv4Y6PDBABIIeJ9QFgncHegdgFoAGc_JjWQsgBCakCVW5FGb7Cgz6oAwHIA8sEqgTrAU_Q9BvqpgAO1--18efq76BRmlY87HmDxrkh_IH1lzfzLonVikHA6C8vJOrc20IZ9NLkXzIzlfD6_K2BsPqv0ha9lfx57WswIzKPqpZ8fjqeaZJXrnEHVFjZ8K2Dw7sGqj_gqCSlufPtQGRGB5QzOXumLO-hbLgaiHfBdzeOkfWiSfxDWHYqKv6L4-7ZWHS1EY6rAvPrF1o0WJlVEjXrfBpGWfX-yi7MWhO-kdiz8GIFafYizbaAX7I74jB87tXRBs9uHGisOkHqd00Iv1tetd2ACK2vT1U7I4Hzxc9Z9Ey4skHlZWpvNKcU-LzABPPji-_eBYgF7ev7jVigBi6AB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcA0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOliPwvC5j7aUA7EJlcfTLMjJ80eACgGYCwHICwGADAGqDQJDTsgNAeoNEwix4PC5j7aUAxVhXggEHUuXEzfwDQKIDgm4E-QD2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYLiIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE&num=1&cid=CAQS0gEABaugfapuEPCg5U6r9IPzHUdZ95mgvdef33xwaKi-lT-L6SClKhusLogHnp86--LDRtzshSupgTo8udniI0ClvrkCtFAb8T6nmA2syoghDDjb0nulOjpim4g0xws5zLjuog9bQ_HQ7qX5hpRwFiHACdQkNXEpaoQ--DUNM_Eh2chOcHb_n3uWvqqwYU2khKNHRGPiH5S7G93vfgaRi5RVrbqjsvO2LCC6nwKiaIinrlM7cMwV1_YCySIjLzg-vzMvBnsFoPLiGvd9-HDJYg732_IYAQ&sig=AOD64_0SQ-YlFC7wF92QAetYlvzcmEelNw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIidvwuY-2lAMVYV4IBB1LlxM3EAEYASAAEgKkCfD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXhD4PNIInUDm5yfZdIB0owaex5e-vxQ0NsP7hyOuvfnguu800UeWpfoQVQna_ICpeTFtSrQ-u_pPSP1nI_q6j3WBzfMuAryV5XRPjarin2ZshVAUXAXQCgWo2Kf3swOQ9IprXDzeWtBNH7HwxLPop2NYbHfBI8EUlb4_x7KHDFFHEhcRv16pxrV_19Z95SFzDgLrQ7du87RrZBCmXIA5PSF-bXmZMnW3Pp8PebQJZ-r91RaIVuD_3Xk4fD8ODElvoos-avwkF4gmQ4z7d9N3kBoRTtACMvdumbtM8KdEtprZc-pzOQSEyHKOol9duUWGIVEFXmFIMl70IXjLYDpl8stMITCCp86r6-abkerC2yjJMEybjQgnKwBL8Triz0UNoFIKBsd_gYR9teqI37t4yYtrgvoiyOvSp_tMt1Wwr_r-GuRpeeHgssx4iJ21OUugyjzm0v35anbXE_j-qAF0O9t2FrHNTYCM-TC2FP1Lw8HPeTWE0P8NPx2KGKNP9DFpD5Oj5v0SD9t0dvZT26euj0HFHKgypbIF926xD_ieztBCkdtxHBTwFzjogyLh9h-CHNFOahUjSejWM5Nye8o5K7_bBaKN-iRU6nIP3GNk3z3bA3sE1OI24AnSzO8eZwYhf2E-EP5P0-Z3HcqhWCQDGRN0yJs-xyNSocffc4p8ev7SF9bsF1NorQ8eQn1VW6ApNVx91hihYU-4np4QwLHnvvfLzUT5_n_OileB54iF0Kb2Lv68RLfhDaY3P8U6zururvlzn_0YDzpC-xDGlhSU5FmnIZ140SbCx-eI7dXMHc-cbUt2hxOAnle9K_YRT7HRUfxf_AXjDxDwdBVQf4GUVgL5N5cAIyX0hh8uGDIHK9xqYqzhe-nYg2Q6S65nlTDz74JXYq93Uy82VzrIJAn5j2qijw0xvTEqpArGZylnmMlvTbI5d3rjM-JNbiqBXT1WyyDALFbwf4jiHV6YZoVqBx5_MquCjThAaxJFSGCBvGTfKHFm-tEC1wCgvRKinoFPtm6cejq8eQ8LXAcXyzmFWQ0AlA2xAoBb7gqwSVppMjwmKVkNMsBdQgODSF7v1Tt8SSoXyJ_G6YGWIY6D94UmTyUiMCWpPl6GykU6wCTlwgnFnuYiC_7FIYXkay03RrFUdTaqAwOpadRNknLqUO1UQN-3EOkDgR24xoEnLtko1qF59Ke3ZHQFYnp53d2RaTWt8aIe8f3y8uF0uoAqLsHrHkBUG65Il9CuIZc4g3mrfwuiVGldmrG2ptNz4ZhJpabhfpslfE3fXzny9CXyYaJ6PBRtgZXcZ19N00V2JwB_zy3AuLDEoS2p7pPfnYhqbrAbIbL_Zocd6Px1K_UpSq04BvN1CHRilQfb_IIiqmmkxuGyrKxANkHK6KcfN3ac6RCcrjyXiIJfSAwoMsilyvBP-YGEg891zu7ze7uUMSTPiLy9AGkArEf8JdezD2iwGcfaoPIj619xiyjVJjAVj7yt3UpR6-xikuPbUz_RNGCDQpVxuSX0lTISk4kBb2ah64jRoccIz81WySJu8jdyQxgsqacycKOL-ighPj059OdW-V21ZLLUOS9uWKdVWvaCx5t1AIgD871YcQUhJhWZVpt8XG83pakVCY2r7hrFg75Hb_PdVoDv5X2xgU0jfHrhr8N0G7wVZoBDM1VcFiyWIGRtKXDkRlW4zgg7yH4jIJq2XrispKryppiQazPKVrwwvxNjHElTkyedcDT91ELzfam94Z6_tyCb2RtFe5R4acLoROkGaL_On8uo8f_Mb1EGAZ361_xC6BCvFsDSUWEngdbkG9j2UWv4k6bczknObxrwAztXz0F5pMvIo-2yRaDS37yTet29LXsG-dzdVjY5mg35L8AbZSZJWbhEU_8fjeyhhQMHoxx4CIAQYYZ2LXiGsLtGWVtQVTnuzcdVJAqSUJHRHSaT5QOnXSS084EFOdjX1IaBffG3KLmEru9fbS8Ch1wIbhXxVW0SJ0e3FTGeARXGnxkI-lpjba5_UzwEBc3xx-idrhmHPPLyUtWtbt3dJF_h2FdyVwyweiDx1OiW_BUCPfTs0ZfUkYdP3S_FOyXZl5yeK6EIPtinyY8QPIn_OyE9AEqKmVSSCGmiGnQSkUIS0DlxDaVKTA1yAqIewwvS31suuLr_DbOZ9tIMWdWN8CLZVqZqjSCc71u1zxZMDJWnGQDxGvZBf5EtM0VViwzteU7BOMQi3ZQFI_6Z_6o2RiaBFzZP0zkMRf9WJYNdFwRfuZCmvOGjKYRQSz-l05MqhoGUlLCdYdAy-AV8Xf91pd_JAtTOgcvdJ8giimlzdetSk0QZP0gHJ1EiZljmDQdUaOzq8Kg-_F4O2_jr0t_7wLlebMIKJhx4dMNNohq3r04d910eqMrCC8MWXW-nrTLAUhzO5YyL7c9qx4KlO_1kkugoCzEgobnpX7Vq-1aRIOqX2ZlA&opi=122715837)

*SSL_alert_type_string()* returns a one letter string indicating the type of the alert specified by **value** .

*SSL_alert_type_string_long()* returns a string indicating the type of the alert specified by **value** .

*SSL_alert_desc_string()* returns a two letter string as a short form describing the reason of the alert specified by **value** .

*SSL_alert_desc_string_long()* returns a string describing the reason of the alert specified by **value** .

## Notes

When one side of an SSL/TLS communication wants to inform the peer about a special situation, it sends an alert. The alert is sent as a special message and does not influence the normal data stream (unless its contents results in the communication being canceled).

A warning alert is sent, when a non-fatal error condition occurs. The "close notify" alert is sent as a warning alert. Other examples for non-fatal errors are certificate errors ("certificate expired", "unsupported certificate"), for which a warning alert may be sent. (The sending party may however decide to send a fatal error.) The receiving side may cancel the connection on reception of a warning alert on it discretion.

Several alert messages must be sent as fatal alert messages as specified by the TLS RFC . A fatal alert always leads to a connection abort.

## Return Values

The following strings can occur for *SSL_alert_type_string()* or *SSL_alert_type_string_long()* :

"W"/"warning"
"F"/"fatal"
"U"/"unknown"
: This indicates that no support is available for this alert type. Probably **value** does not contain a correct alert message.

The following strings can occur for *SSL_alert_desc_string()* or *SSL_alert_desc_string_long()* :
" CN "/"close notify"
: The connection shall be closed. This is a warning alert.

" UM "/"unexpected message"
: An inappropriate message was received. This alert is always fatal and should never be observed in communication between proper implementations.

" BM "/"bad record mac"
: This alert is returned if a record is received with an incorrect MAC . This message is always fatal.

" DF "/"decompression failure"
: The decompression function received improper input (e.g. data that would expand to excessive length). This message is always fatal.

" HF "/"handshake failure"
: Reception of a handshake_failure alert message indicates that the sender was unable to negotiate an acceptable set of security parameters given the options available. This is a fatal error.

" NC "/"no certificate"
: A client, that was asked to send a certificate, does not send a certificate (SSLv3 only).

" BC "/"bad certificate"
: A certificate was corrupt, contained signatures that did not verify correctly, etc

" UC "/"unsupported certificate"
: A certificate was of an unsupported type.

" CR "/"certificate revoked"
: A certificate was revoked by its signer.

" CE "/"certificate expired"
: A certificate has expired or is not currently valid.

" CU "/"certificate unknown"
: Some other (unspecified) issue arose in processing the certificate, rendering it unacceptable.

" IP "/"illegal parameter"
: A field in the handshake was out of range or inconsistent with other fields. This is always fatal.

" DC "/"decryption failed"
: A TLSCiphertext decrypted in an invalid way: either it wasn't an even multiple of the block length or its padding values, when checked, weren't correct. This message is always fatal.

" RO "/"record overflow"
: A TLSCiphertext record was received which had a length more than 2^14+2048 bytes, or a record decrypted to a TLSCompressed record with more than 2^14+1024 bytes. This message is always fatal.

" CA "/"unknown CA "
: A valid certificate chain or partial chain was received, but the certificate was not accepted because the CA certificate could not be located or couldn't be matched with a known, trusted CA . This message is always fatal.

" AD "/"access denied"
: A valid certificate was received, but when access control was applied, the sender decided not to proceed with negotiation. This message is always fatal.

" DE "/"decode error"
: A message could not be decoded because some field was out of the specified range or the length of the message was incorrect. This message is always fatal.

" CY "/"decrypt error"
: A handshake cryptographic operation failed, including being unable to correctly verify a signature, decrypt a key exchange, or validate a finished message.

" ER "/"export restriction"
: A negotiation not in compliance with export restrictions was detected; for example, attempting to transfer a 1024 bit ephemeral RSA key for the RSA_EXPORT handshake method. This message is always fatal.

" PV "/"protocol version"
: The protocol version the client has attempted to negotiate is recognized, but not supported. (For example, old protocol versions might be avoided for security reasons). This message is always fatal.

" IS "/"insufficient security"
: Returned instead of handshake_failure when a negotiation has failed specifically because the server requires ciphers more secure than those supported by the client. This message is always fatal.

" IE "/"internal error"
: An internal error unrelated to the peer or the correctness of the protocol makes it impossible to continue (such as a memory allocation failure). This message is always fatal.

" US "/"user canceled"
: This handshake is being canceled for some reason unrelated to a protocol failure. If the user cancels an operation after the handshake is complete, just closing the connection by sending a close_notify is more appropriate. This alert should be followed by a close_notify. This message is generally a warning.

" NR "/"no renegotiation"
: Sent by the client in response to a hello request or by the server in response to a client hello after initial handshaking. Either of these would normally lead to renegotiation; when that is not appropriate, the recipient should respond with this alert; at that point, the original requester can decide whether to proceed with the connection. One case where this would be appropriate would be where a server has spawned a process to satisfy a request; the process might receive security parameters (key length, authentication, etc.) at startup and it might be difficult to communicate changes to these parameters after that point. This message is always a warning.

" UK "/"unknown"
: This indicates that no description is available for this alert type. Probably **value** does not contain a correct alert message.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_info_callback](https://linux.die.net/man/3/ssl_ctx_set_info_callback)** (3)