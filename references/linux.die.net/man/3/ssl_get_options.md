---
title: "ssl_get_options(3): change SSL options - Linux man page"
source: "https://linux.die.net/man/3/ssl_get_options"
---

# ssl_get_options(3) - Linux man page

## Name

SSL_CTX_set_options, SSL_set_options, SSL_CTX_clear_options, SSL_clear_options, SSL_CTX_get_options, SSL_get_options, SSL_get_secure_renegotiation_support - manipulate SSL options

## Synopsis

```
#include <openssl/ssl.h>

long SSL_CTX_set_options(SSL_CTX *ctx, long options);
long SSL_set_options(SSL *ssl, long options);

long SSL_CTX_clear_options(SSL_CTX *ctx, long options);
long SSL_clear_options(SSL *ssl, long options);

long SSL_CTX_get_options(SSL_CTX *ctx);
long SSL_get_options(SSL *ssl);

long SSL_get_secure_renegotiation_support(SSL *ssl);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNLbTZ2ZldLczVRREZaZ2VSQWdkSjRrMWNRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARKEEQr1EGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3Y0amRYNHRTcEhjMTNzS3JvdXdYOVlxMms3c1o2ZWxUd2dqeHpBdC1Yc2FrdFdqYlpzdF9QNkZ2eV9YaHlZOVJGNHQ1X2hRb29WSDR3b2V1bmFVTUJ4SkpXVDRSNHdVeVZLYlpSRjgxclVNS1JrYllTLUZ0NXhXQ1htVUFaME5XQ2tNU1drV2RkM1lOTEdTUU52OXhpbThxZWlUX3FjTEJsQkhvNHpJN1pCWXJRc1VuWVRJTGUyX0JLcHZCeUlrQjk5MkUwWXY1RTk4ZWIwVk9jZWU2emFKWGt2VUFjd1B6ZGdLcG1RaTl1aGdrbmRIc2RGSS12MFI0ZkdVZVpJYXBrdFlUbGRoSmtZNHF3QkJ0N3ZlLS1fcTJNQ2tSOE1kSlZKeDlEZGRQQ1ktRXRVVnVOSkNBeFRYSWZRNXVLOHoyOFJ5N1diZXQxLW5FR3hqSGdRZ25aTExwTFlYakkxbndkdEd6Mkl5aExkYXF2ellhMDRkcVN1a0NEcGZlbVlnMllOT003djFTcUR0TnJpdGJTTXBuTVgyYkZvSG5IY2R0cDItaTJBUlh3YlhSR2hlY2doWER0X0ZvT2tJWnlVWEVVTTBBNElTSjU2bHhwMVpXN3hYR2E4alFLeEVObHhIc3pTcGxmcGN6MEdLbU9zeXotYXdzZFRLcFl5eWV6b1JKWUltX1VXTEZkVERxdHgyTlJHQzlvSTBDT2lkMEQwc2psc2o0WlMtakNBMWVxVklRSFdVbFUydTBLSVZ4OEhVTXMtOXhXUXF6eWROMWRia0pSeEpKN3N2RnNGR0JadVVLMWhvZXRmY1BfZFhXOWlOeGlIb0hzYTNJN3dYQTRnbUN1MHZYRnZqelI0alhZNXVRZlNUd0YtNFhwanRLNEhoTlFFTGZ2OVdWdFhiQkdnclRKUVU3NXNIYlRtTWloQ3ozeGpuSG9oNVk3NmtDeGFkSFVQb1IyNnc4NjhwZmh2Vjh3ZC1kUUpVd1BVQTIwLXFSWnMySHUyLVhkaWxyRkpyT2ZYRzNsMGNxTUl1STJvNjNYUUl0QnZIVUVyVG5WaDFiS1dYUWJVRHcwME1FbDJ1ODNWNnJFNVZ1RUVJTFdqVHZxbnJnajM2RnB1ZFVPOU9PTWRxT0ZXRjRYVjJvbS1pZFppSzY1d01NdWFLc0tQYy1iVXRtM3F5VjhmNTloMnFCcnNQYXh4Z0lYaEUwd1Rtbk9xTlBkQXZpUW9OZmlqOFYtX0ZGV3gwby1rT0JJRnlyZUxrd092aUVOdkZMTERjUVhCVFJHUF9mUGxyNXMyb1RIXzZfRm1yY0ZBZzgyUlp5bzN5dFU5QkNUVUJkUGNMRzlOUTBBbFQ0ZlZKZTk2QW9jTXFsbjlMem9Od3R1VnI4QmpYSzJqLTVxX3pCend5RTAwSng3a1BMdE5XMXdDYmg1UEJfUlJOV1lobnpteGtnZWE3NHBmWjJtZXpldWZHdkdDY05weTBxZ0hLX0ZQZzlBSkFqNy1aLU9oV0RJajRNNldXdlFnZWtfZGgxaEdNNjFxcHVtbkxjR1p6c0hoNEUxRFEwbUNKQXEzTENmUXBmX0RtZUo0NHhUcHlKdVo1aHVTaFJmX1VEUExpVllWMGVCeVktNjYtMGRFVkdrSDl5N0hNR09TNTdqWU9VQ2tIQU9UQl9oVDE4SzEwMEJ5S1pPMFAwMk1uTXYxUEdvOWRBOS1zakhJeHl0eG9nZnRGT1plcTE3UVhFc096S0hhclhadEQtTXB4Z2VwQzQ5R1dqUHRkSldhY183eGhKZ3dOZGp2c1ctdzhKN1pKN1BJZUNtMEFuSXRaZ3hNLXJqSW1tOFIzMThIYVozUWVia09tdzdycHVJSUJYM0h6NW1pb1Y0amc0MnZuYkFlNG9IS1FnelYmc2FpPUFNZmwtWVF2Q2lwRFVVaFBzd253UFM1R1dzUE55WlVBS0NINnZ4TGNFMW1sN09JOGpjamxacXZCTmstSDR2Yk1QMTBVbHRwNU81RFp3dm9JZEhYd3Fyd2oyZFRZRTg1ZXhUR2xYUVJVUHpuLTE2UThqMi0tRW5Cc2E1SWhMUG1ncE1tVXU3NmRnSTR0eVI1bnE3UHZPQjI2MU1uRmwwSnl5VS1obnd5TlBqcGRBa0pFNlBsUFZULUtxbzFlNnZRU1k2ZDJtYUVrN3YxR1ZwRlVHODEyTGNCTFlBaElFbjlfQ1ZoWURwZDFMeDFTZjRUQ016QnotS0xROGNMbllvTWZiZFQ3NksyejJRaVdQVjVKampFZ3ZzNk5YaGxGVHBManR4NHZfUXNCOXRSV2d5NGRLMHctRHRTcDljREdjTXI0T2xpU2xOdk8tbG1sYl9mZHZ1dmtVdDRGbG02R0RBJnNpZz1DZzBBcktKU3pLc3dXdndscEtzNUVBRSZjaWQ9Q0FRUzBRRUFCYXVnZmN5M3NveF9yZURiWEQ4YzRRWHhlc01OQXhYczh4bk9hZ3RjVFBxaW9pZ0lVSHZkZWFhekVnOE80QmptMkFxaTFBVU1iT2ZuM0hzcF9zRUVfUFdHWlZ4WEJsODlCeXNMNGxld3ZISDZBSnE2emFQeDNScmszTnVPbjZ4bDQycWw1cEpHdndvX0U4bXJEekR3bVNRNmNlVmlNczFGVFFHN1FGbDlyTHBVY3N1UWsyR0gzdW5vNGRuV3hNazN6Vm1rRl9vak1zRlZtLVFBdkdaNVc0Qm1vTDkyUDlvSW9oTDl3RnE4WS11OTZzNV90R2I4eWxsT0dGRkI2RDZ2Skl1VUFtOFllQ2N6amRmSWotTDg0eGdCEgAaACABKAAwBDgAGh4KGkNLbTZ2ZldLczVRREZaZ2VSQWdkSjRrMWNREAU" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CiGZts8MCaumUNZi9kPIPp5LWiQee4crOhgGZyqmZxRXa2R4QASCHifUBYJ2h34HYBaABnPyY1kLIAQGpAvkyghqNwYM-qAMByAPLBKoE5QFP0Bso8xUBpvavr4RQlfh-miC-AaJB6HEVsPzPzgr-GwwF8X4Bdx7OXSmxMN0pIXjeKFC76yUXOjhDMCJGXs3ZetUKfgfHPUQ7Z85vCcXLmZn7tZMVUtWXK400J2bNbRzOZ-PN3ZgPDwc18lU76A7Xj3RqGN9_4rS1sdSQ1WHOYuxhLsh49OJJ1UsTKf3Sjw367orBO17pvyVHRlCCo_ZwQ41i139H-lYJcqx5GPNdCjwymOnLFlrua_08xjiAzoo5eWbNxqhX3AQu-4V04zN3pSBmzPZMr-MLaYe8MQJb55pLXofJwATz44vv3gWIBe3r-41YgAectOm1HagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY96W99YqzlAOxCZXH0yzIyfNHgAoBmAsByAsBogwMKgoKCI7fsQKV4rECqg0CQ07IDQHqDRMIrb-99YqzlAMVmB5ECB0niTVx8A0CiA4J2BMDiBQC0BUByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAADs80ASCjE4NjI3Nzk2NDIYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE&num=1&cid=CAQS0QEABaugfcy3sox_reDbXD8c4QXxesMNAxXs8xnOagtcTPqioigIUHvdeaazEg8O4Bjm2Aqi1AUMbOfn3Hsp_sEE_PWGZVxXBl89BysL4lewvHH6AJq6zaPx3Rrk3NuOn6xl42ql5pJGvwo_E8mrDzDwmSQ6ceViMs1FTQG7QFl9rLpUcsuQk2GH3uno4dnWxMk3zVmkF_ojMsFVm-QAvGZ5W4BmoL92P9oIohL9wFq8Y-u96s5_tGb8yllOGFFB6D6vJIuUAm8YeCczjdfIj-L84xgB&sig=AOD64_1AVbOtVrWibgpNpKO_KFN44eKpvA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMIqbq99YqzlAMVmB5ECB0niTVxEAEYASAAEgJTKvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUwqTOBhTNGfY9cvAIauGRM8AM7DT8uTRdDEy9_nwBuXDIjdD7bLoftZPKIt6alsbrFaK1Xc1XQ_OhP-Oj5s-Xd42kf-w6yB0mApKi7c8yADG-rQJB93IpIZH0Z2hZdZfoujadfOauNUfVdnb7JhY1MP-40OT60bJ4cCpeDTxV-4iR7ZdMvL3uAasWCaCIkoGFaii09FDdW-wusK4aLONjxAWi6JTb-6nrUI9J23rTkFWWS8dDXhyO_QS9AjyedeUpW3yN_0LTIAKr1AuOGP36ljj7DkT3ykC0M8sDWD2-XAzKlCJIfS0jz4syLKO-XPLFNL6Er9A9G6vnhRMECvyh5ix-U7j7XuWFf6-EcnBO3Va4mJtGZxY1EG5QVT7XOL1TdbWmBqKQoOzrV0KFhd3JcSzLHBJARpN9I-ktZwRRIwrdFFB7Ho-ciSQUvhGScuSZAdlSj_uRegJtFcsKgjmewtXTKdK1x8FRGyCgnQoB-lMK9vwurk4nKJKYcMDBnBR6qe5xu9lbtpmfJPTl508v1VaxzI5VE5iZ739WoggJtsInGKI_cmsitIEh4uP3hrHQe20cPAdGfYYAq4HKzUoLKq5myYMUwKZiiTIdxfBHzmlBGR0iRAPrjaDnkezsXypPGD9rx2LYEUnPRaPFF8_3735sgg9zpoLFqSINWrKRHE09HFH9UhvAz9axGSd3vXHIIL8hPUtASLW-EGfDAkZeJvqa8XP9h3PZCAh-oj2fFFNH8Y8mo1A9c-YSHVY-MeLN4fwteK8KoaNFZVtr_FoIr4wF5kcENFjxTciWhylwDta79uo9oKUeiZdYsZ9K2a-i786DMlnNmXBwPyGHj1ohcY9_uWM6yh-cDM1rsDcGN5HdyaspphYy2ovLQqx56XE4jlUPp7VhnENqYLzqWhvfpxd3KJXukwbo21rGTpMByxLjSUlu8AECu8KRYQJbS46RNbwEBXIsuvEk7exdKTby8bDfeye-Aq_VsLg_w4_l3hWnuFW4AIWBpvWVfaH9QRpxMRCDUT7xO8HBQQQaDJFR6sxbDdywF3Had6D76c0F8cZOAB2VTf7svlzHrYwZQP7N8mUZcxpVHDzW-9Hg_woKz5dGC3tgUnL2eFwoWD-c4uI3PUQGaK-iNW8gFL8UShSEFyttfcbxyKomdsFUKkOdNVkOT-U3tgs6IfJzwjA2BySGqtl4VR77KJ10Ul6L6gFlzaNI6u9_sUw6okjwQAg73L6PkT_JmJ-ikrbGZCcqhPUaWMD_Ly-2mDSv8H7UcZa80IelqiopSI7hyUr-mtGOd0BsUGJEnfjnt4RKm6s888a1EIlKy5KHP8LIVTRWPed4n4w60Vj1tz4_0rAhL8eMh_N79jwupbEXL0LPoZP6LkqnY50zLDAzy0JCQYqOv8efj8mA_WEc9_Y8WNY3VXM7ewKtSSQWMrE3d6kU7-myh12k-5X2cA8rI0byeaZgHqdXjsrBJvGb_safHya6EI50udO-W_OJ4y4txS8KEJZ3dMKkoaiifNKtFOu_0BTvWUXne5YBfQa_B-WIafYx99hIImnBTISXSkHTHDZFJzwOk4OwOzMN8KZSluhOlXmptT5Zeu272-ZSPKQ03zJK4uvWFLy3EDj4BfV9giHrZFw3DkAWCKN9nxynW6RKWwH9pFjKtfp2uBsm3tRF2EV7LVgqQGlt-2SKSzZRq31y-8b_9lsY53bfjtyGhP5-pMZEw9-vD-JY9X02r7oQyzJGqEq2XMH0FVIng-9jR7AW19ntRPlk5cxN-yUzgNu4Buj1WFbNBpdWjg-85xo44BTLW3efTl-FbQJQS5Oz72iVrUsX3lDQpnbQVBWF-lEe2FhG9h9xJikAUka38Ypg1NFLnYZ2s8_GzBtM70O3RyMYL22HCt94Qk3p8v-7sLt9n7vwynnlLwhjqFP2qT8I4bSRWH1Yj9LzcrE7LM2i3e19CNrAQ639RcwiPKR4ovYkwa5iaEBgfG_Vu9RTR7TJBfv-EHibrujUY0IMPbj686LEvAWcNb2Zb2jAuuNMyvtMMdoViS41sXL9BzAOZkcQc52I4JeDB0Fq5mwh-NskTdMuO5ESQfIElGUfuK4dXLFeQuML2wpn18PsNYCY7iWyCbg8E6diZwskxipZN57nHYTmqgUh77Y7k1pUO300zhITrMP0u40nCNTcgLxjdSwzGsG4Jo7ea7xuRGBELfGLWpkiGoXSSM7umatjpEWJl0Z_cZLh6HF41KXzIBa_1G1BYTqV12IuF46blxx0mEbLaxN8Ujud_zz5D1y64ZUtNBJQLm-FsXRq5aiiilcJYs76yHh88Cooe9gX0XkK_FNp32fkaLq-A57iIBl5WiXyZ-nHWQHxBBvPpdCIi0126xCjsvSr5g6018YIx47OYk0lDfLYfOxzMt32qDyQNzVH9erFugMLdAY-91eJ3l9m1PjsmIzs&opi=122715837)

Note: all these functions are implemented using macros.

*SSL_CTX_set_options()* adds the options set via bitmask in **options** to **ctx** . Options already set before are not cleared!

*SSL_set_options()* adds the options set via bitmask in **options** to **ssl** . Options already set before are not cleared!

*SSL_CTX_clear_options()* clears the options set via bitmask in **options** to **ctx** .

*SSL_clear_options()* clears the options set via bitmask in **options** to **ssl** .

*SSL_CTX_get_options()* returns the options set for **ctx** .

*SSL_get_options()* returns the options set for **ssl** .

*SSL_get_secure_renegotiation_support()* indicates whether the peer supports secure renegotiation.

## Notes

The behaviour of the SSL library can be changed by setting several options. The options are coded as bitmasks and can be combined by a logical **or** operation (|).

*SSL_CTX_set_options()* and *SSL_set_options()* affect the (external) protocol behaviour of the SSL library. The (internal) behaviour of the API can be changed by using the similar **[ssl_ctx_set_mode](https://linux.die.net/man/3/ssl_ctx_set_mode)** (3) and *SSL_set_mode()* functions.

During a handshake, the option settings of the SSL object are used. When a new SSL object is created from a context using *SSL_new()* , the current option setting is copied. Changes to **ctx** do not affect already created SSL objects. *SSL_clear()* does not affect the settings.

The following **bug workaround** options are available:

SSL_OP_MICROSOFT_SESS_ID_BUG
: www.microsoft.com - when talking SSLv2, if session-id reuse is performed, the session-id passed back in the server-finished message is different from the one decided upon.

SSL_OP_NETSCAPE_CHALLENGE_BUG
: Netscape-Commerce/1.12, when talking SSLv2, accepts a 32 byte challenge but then appears to only use 16 bytes when generating the encryption keys. Using 16 bytes is ok but it should be ok to use 32. According to the SSLv3 spec, one should use 32 bytes for the challenge when operating in SSLv2/v3 compatibility mode, but as mentioned above, this breaks this server so 16 bytes is the way to go.

SSL_OP_NETSCAPE_REUSE_CIPHER_CHANGE_BUG
: As of OpenSSL 0.9.8q and 1.0.0c, this option has no effect.

SSL_OP_SSLREF2_REUSE_CERT_TYPE_BUG
: ...

SSL_OP_MICROSOFT_BIG_SSLV3_BUFFER
: ...

SSL_OP_MSIE_SSLV2_RSA_PADDING
: As of OpenSSL 0.9.7h and 0.9.8a, this option has no effect.

SSL_OP_SSLEAY_080_CLIENT_DH_BUG
: ...

SSL_OP_TLS_D5_BUG
: ...

SSL_OP_TLS_BLOCK_PADDING_BUG
: ...

SSL_OP_DONT_INSERT_EMPTY_FRAGMENTS
: Disables a countermeasure against a SSL 3.0/TLS 1.0 protocol vulnerability affecting CBC ciphers, which cannot be handled by some broken SSL implementations. This option has no effect for connections using other ciphers.

SSL_OP_ALL
: All of the above bug workarounds.

It is usually safe to use **SSL_OP_ALL** to enable the bug workaround options if compatibility with somewhat broken implementations is desired.

The following **modifying** options are available:
SSL_OP_TLS_ROLLBACK_BUG
: 
  Disable version rollback attack detection.
  
  During the client key exchange, the client must send the same information about acceptable SSL/TLS protocol levels as during the first hello. Some clients violate this rule by adapting to the server's answer. (Example: the client sends a SSLv2 hello and accepts up to SSLv3.1=TLSv1, the server only understands up to SSLv3. In this case the client must still use the same SSLv3.1=TLSv1 announcement. Some clients step down to SSLv3 with respect to the server's answer and violate the version rollback protection.)

SSL_OP_SINGLE_DH_USE
: Always create a new key when using temporary/ephemeral DH parameters (see **[ssl_ctx_set_tmp_dh_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_dh_callback)** (3)). This option must be used to prevent small subgroup attacks, when the DH parameters were not generated using "strong" primes (e.g. when using DSA-parameters, see **[dhparam](https://linux.die.net/man/1/dhparam)** (1)). If "strong" primes were used, it is not strictly necessary to generate a new DH key during each handshake but it is also recommended. **SSL_OP_SINGLE_DH_USE** should therefore be enabled whenever temporary/ephemeral DH parameters are used.

SSL_OP_EPHEMERAL_RSA
: Always use ephemeral (temporary) RSA key when doing RSA operations (see **[ssl_ctx_set_tmp_rsa_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_rsa_callback)** (3)). According to the specifications this is only done, when a RSA key can only be used for signature operations (namely under export ciphers with restricted RSA keylength). By setting this option, ephemeral RSA keys are always used. This option breaks compatibility with the SSL/TLS specifications and may lead to interoperability problems with clients and should therefore never be used. Ciphers with EDH (ephemeral Diffie-Hellman) key exchange should be used instead.

SSL_OP_CIPHER_SERVER_PREFERENCE
: When choosing a cipher, use the server's preferences instead of the client preferences. When not set, the SSL server will always follow the clients preferences. When set, the SSLv3/TLSv1 server will choose following its own preferences. Because of the different protocol, for SSLv2 the server will send its list of preferences to the client and the client chooses.

SSL_OP_PKCS1_CHECK_1
: ...

SSL_OP_PKCS1_CHECK_2
: ...

SSL_OP_NETSCAPE_CA_DN_BUG
: If we accept a netscape connection, demand a client cert, have a non-self-signed CA which does not have its CA in netscape, and the browser has a cert, it will crash/hang. Works for 3.x and 4.xbeta

SSL_OP_NETSCAPE_DEMO_CIPHER_CHANGE_BUG
: ...

SSL_OP_NO_SSLv2
: Do not use the SSLv2 protocol.

SSL_OP_NO_SSLv3
: Do not use the SSLv3 protocol.

SSL_OP_NO_TLSv1
: Do not use the TLSv1 protocol.

SSL_OP_NO_SESSION_RESUMPTION_ON_RENEGOTIATION
: When performing renegotiation as a server, always start a new session (i.e., session resumption requests are only accepted in the initial handshake). This option is not needed for clients.

SSL_OP_NO_TICKET
: 
  Normally clients and servers will, where possible, transparently make use of RFC4507bis tickets for stateless session resumption.
  
  If this option is set this functionality is disabled and tickets will not be used by clients or servers.

SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION
: Allow legacy insecure renegotiation between OpenSSL and unpatched clients or servers. See the **SECURE RENEGOTIATION** section for more details.

SSL_OP_LEGACY_SERVER_CONNECT
: Allow legacy insecure renegotiation between OpenSSL and unpatched servers **only** : this option is currently set by default. See the **SECURE RENEGOTIATION** section for more details.

## Secure Renegotiation

OpenSSL 0.9.8m and later always attempts to use secure renegotiation as described in RFC5746 . This counters the prefix attack described in CVE-2009-3555 and elsewhere.

The deprecated and highly broken SSLv2 protocol does not support renegotiation at all: its use is **strongly** discouraged.

This attack has far reaching consequences which application writers should be aware of. In the description below an implementation supporting secure renegotiation is referred to as *patched* . A server not supporting secure renegotiation is referred to as *unpatched* .

The following sections describe the operations permitted by OpenSSL's secure renegotiation implementation.

**Patched client and server**

Connections and renegotiation are always permitted by OpenSSL implementations.

**Unpatched client and patched OpenSSL server**

The initial connection suceeds but client renegotiation is denied by the server with a **no_renegotiation** warning alert if TLS v1.0 is used or a fatal **handshake_failure** alert in SSL v3.0.

If the patched OpenSSL server attempts to renegotiate a fatal **handshake_failure** alert is sent. This is because the server code may be unaware of the unpatched nature of the client.

If the option **SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION** is set then renegotiation **always** succeeds.

**NB:** a bug in OpenSSL clients earlier than 0.9.8m (all of which are unpatched) will result in the connection hanging if it receives a **no_renegotiation** alert. OpenSSL versions 0.9.8m and later will regard a **no_renegotiation** alert as fatal and respond with a fatal **handshake_failure** alert. This is because the OpenSSL API currently has no provision to indicate to an application that a renegotiation attempt was refused.

**Patched OpenSSL client and unpatched server.**

If the option **SSL_OP_LEGACY_SERVER_CONNECT** or **SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION** is set then initial connections and renegotiation between patched OpenSSL clients and unpatched servers succeeds. If neither option is set then initial connections to unpatched servers will fail.

The option **SSL_OP_LEGACY_SERVER_CONNECT** is currently set by default even though it has security implications: otherwise it would be impossible to connect to unpatched servers (i.e. all of them initially) and this is clearly not acceptable. Renegotiation is permitted because this does not add any additional security issues: during an attack clients do not see any renegotiations anyway.

As more servers become patched the option **SSL_OP_LEGACY_SERVER_CONNECT** will **not** be set by default in a future version of OpenSSL.

OpenSSL client applications wishing to ensure they can connect to unpatched servers should always **set SSL_OP_LEGACY_SERVER_CONNECT**

OpenSSL client applications that want to ensure they can **not** connect to unpatched servers (and thus avoid any security issues) should always **clear SSL_OP_LEGACY_SERVER_CONNECT** using *SSL_CTX_clear_options()* or *SSL_clear_options()* .

The difference between the **SSL_OP_LEGACY_SERVER_CONNECT** and **SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION** options is that **SSL_OP_LEGACY_SERVER_CONNECT** enables initial connections and secure renegotiation between OpenSSL clients and unpatched servers **only** , while **SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION** allows initial connections and renegotiation between OpenSSL and unpatched clients or servers.

## Return Values

*SSL_CTX_set_options()* and *SSL_set_options()* return the new options bitmask after adding **options** .

*SSL_CTX_clear_options()* and *SSL_clear_options()* return the new options bitmask after clearing **options** .

*SSL_CTX_get_options()* and *SSL_get_options()* return the current bitmask.

*SSL_get_secure_renegotiation_support()* returns 1 is the peer supports secure renegotiation and 0 if it does not.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_new](https://linux.die.net/man/3/ssl_new)** (3), **[ssl_clear](https://linux.die.net/man/3/ssl_clear)** (3), **[ssl_ctx_set_tmp_dh_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_dh_callback)** (3), **[ssl_ctx_set_tmp_rsa_callback](https://linux.die.net/man/3/ssl_ctx_set_tmp_rsa_callback)** (3), **[dhparam](https://linux.die.net/man/1/dhparam)** (1)

## History

**SSL_OP_CIPHER_SERVER_PREFERENCE** and **SSL_OP_NO_SESSION_RESUMPTION_ON_RENEGOTIATION** have been added in OpenSSL 0.9.7.

**SSL_OP_TLS_ROLLBACK_BUG** has been added in OpenSSL 0.9.6 and was automatically enabled with **SSL_OP_ALL** . As of 0.9.7, it is no longer included in **SSL_OP_ALL** and must be explicitly set.

**SSL_OP_DONT_INSERT_EMPTY_FRAGMENTS** has been added in OpenSSL 0.9.6e. Versions up to OpenSSL 0.9.6c do not include the countermeasure that can be disabled with this option (in OpenSSL 0.9.6d, it was always enabled).

*SSL_CTX_clear_options()* and *SSL_clear_options()* were first added in OpenSSL 0.9.8m.

**SSL_OP_ALLOW_UNSAFE_LEGACY_RENEGOTIATION** , **SSL_OP_LEGACY_SERVER_CONNECT** and the function *SSL_get_secure_renegotiation_support()* were first added in OpenSSL 0.9.8m.