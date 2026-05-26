---
title: pthread_attr_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/pthread_attr_destroy"
---

# pthread_attr_destroy(3) - Linux man page

## Name

pthread_attr_init, pthread_attr_destroy - initialize and destroy thread attributes object

## Synopsis

```
#include <pthread.h>

int pthread_attr_init(pthread_attr_t *  attr  );
int pthread_attr_destroy(pthread_attr_t *  attr  );

 Compile and link with  -pthread .
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CqoBCkVtb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0pQX3BlcnNvbl9yZWdpb25fY29kZV80YTUwMmQ0YjQxNGU1NDRmLmpzb24SGkNNbkF3dUNkczVRREZjeGFBQVlkRm9JWENBGAEiKgjYEhCcoQEYgM09IIDNPSgCMAI4AV3NzEw9YPPoqQTqAQgIBRAAGAUgBSj_0uv5-v____8BMP_S6_kCOAFAAUgAUAESswcKpAdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzUTFORlNWNjdocXBPQ2NRT0ZZM2JuU2VLTmd1V1RhblJVQWtkUGh0bV9rdnVpSWJhUWVkR2hLT1F5akZaSVM3YjFpaERKWXkxbVkyaU9pbExxOXBBam1qcGJLa0FsSkxDbm5LcjBfNjlfaE9vN0htNHB0UGpRRjlnRlRfZ0tHbjhHc3V0MTh5Rm1pZUlEMGt0Vmc2YnY5WnhLdDdqNWdUT2VjSGZjV1poYnhaMHdON01UaFBEMkdxSDBwQmZqUFR1ek1CaGhtbngtYzhuckg0YUQtOEkmc2FpPUFNZmwtWVNSeEdKV3BrMkl2RDZVT3FJX3JpM1lwRTFnVnVEcU5QVGpJLWE5SlREc040OTRwYk1CNDM5MkVVQkVzcmpyQlVubzRGTm1ZNmFZQm5ET0RsNDJFRmFjejFmVk9Ec1hKZmxJVF96Q2l5NEdkYk9acUhrUnJJbUJpSDdpUFo3NHlYX0ZqSG1yNjFMYkVHVnBrUndzTUJidFg4OGxrVmJmTlNhOTNGT19HWTJOZkFWVDF0RWdkUVZiX2dZN1BpUTJCOXB3T0tTRWZpbDV1ZmhCNWdKakVWZ19VaWVFd2lOU256ZVBnZTFSVENiLWVnNDd2UG5CTFQ3M0xmRXVfVHFSNWdRX2s1b1dZYjNONnI2NWpVWGVkTkl6SzkwZjhjaGJDRjdTa0I5TVRnbTVPbURKSVJlQS01QmRDdEVIdUc2bGhRdUZSQm8mc2lnPUNnMEFyS0pTekRaSmctdWQ0Mi1uRUFFJmNpZD1DQVFTMEFFQUJhdWdmZmhVOGVKQVVEN1B2MlFlbkxDV2hBVUdsUC11RmxQN3ZNalFoelRtbjZ1R3luNExXcllsVGVYMlRFR1NTSGYtb3pFY05HeDhVYXYwWHJzblJodVZDSldEX0pHUHFtQVpKRXM4UHZyTUlwU3dTaEtMR0Q0WlgzSDlFQlpWZ0lPTkxBYVhRRUZ2Y1hwX3JTRDRCMmU1cEpJRTB6Zjg0Z1U5Z1AzVmNqMDRlMHFYbnVuS0toVXpQN3hRQzRCOWxkWDdrOE5KQVhWQ2RRdmlrWUF6a2pQWXJJU3BEZ1RqSXNvYzE1bnJQcndCa2ROOFdTVHZIT2QyODVIRkhQOWhQM0gtTWlPb3ZfSWtwdzYzVFJ3QUdBRRIAGgAgASgAMAQ4ABoeChpDTW5Bd3VDZHM1UURGY3hhQUFZZEZvSVhDQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="en" data-creative-load-listener="">[Free ChatGPT  
Extension](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CsXPbdNcCasm2C8y1geAPloTeQJ2jpPyCAfblrOjYEWQQASCHifUBYImLxIT0E6ABj9Ge7CnIAQGoAwHIA8sEqgSHAk_QQDrxCdzj0vb0te5Xoa9iDyo4Qevr3DW-NtSFjECk1gFBBd9yUAxigky-QWM9ndDV6v6wPyQSkoMmARykPbpWBov4hZuThDcDsYKPz1LdLkwmnTaWYX1Gf0s7WqFyoFzKAoTvSwYonmh3ELpJ3pCXezGMuhjHew4qTZvgRJsdFPpvUYT691y2PKJwijR8nmMqYj_qckpqm_3mn_K6-3_s1yMvjIi9pI3RnyNAk4GL2hhUEYeHTtc4KsfW5926FKB6Gv0gBl1MiZRGzbsPRvm-Uk7wtMTdu7w7qUWr68lkqP3ty2iGl6Q_vZOnljluebfzx2amMoC5r0waiGlxaoOpvg_ECRSVwAStx8LNuASIBZDkvLZMgAePie_LBKgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-6XB4J2zlAOxCTMiLP6wxgTigAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIs8TC4J2zlAMVzFoABh0WghcI8A0CiA4J2BMMiBQY0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECF6kASCjE4NjI3Nzk2NDIYAbIYCRICsV8YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE&num=1&cid=CAQS0AEABaugffhU8eJAUD7Pv2QenLCWhAUGlP-uFlP7vMjQhzTmn6uGyn4LWrYlTeX2TEGSSHf-ozEcNGx8Uav0XrsnRhuVCJWD_JGPqmAZJEs8PvrMIpSwShKLGD4ZX3H9EBZVgIONLAaXQEFvcXp_rSD4B2e5pJIE0zf84gU9gP3Vcj04e0qXnunKKhUzP7xQC4B9ldX7k8NJAXVCdQvikYAzkjPYrISpDgTjIsoc15nrPrwBkdN8WSTvHOd285HFHP9hP3H-MiOov_Ikpw63TRwAGAE&sig=AOD64_397XFNcglyUdD4vWkd56lTp9_rTA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://sider.ai/apps/lp-chatgpt%3Fsource%3Dgg%26p1%3Dai%26p2%3Ddisplay%26gad_source%3D5%26gad_campaignid%3D20515336720%26gclid%3DEAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE)[ChatGPT Browser Plugin as your AI  
assistant on any page](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CsXPbdNcCasm2C8y1geAPloTeQJ2jpPyCAfblrOjYEWQQASCHifUBYImLxIT0E6ABj9Ge7CnIAQGoAwHIA8sEqgSHAk_QQDrxCdzj0vb0te5Xoa9iDyo4Qevr3DW-NtSFjECk1gFBBd9yUAxigky-QWM9ndDV6v6wPyQSkoMmARykPbpWBov4hZuThDcDsYKPz1LdLkwmnTaWYX1Gf0s7WqFyoFzKAoTvSwYonmh3ELpJ3pCXezGMuhjHew4qTZvgRJsdFPpvUYT691y2PKJwijR8nmMqYj_qckpqm_3mn_K6-3_s1yMvjIi9pI3RnyNAk4GL2hhUEYeHTtc4KsfW5926FKB6Gv0gBl1MiZRGzbsPRvm-Uk7wtMTdu7w7qUWr68lkqP3ty2iGl6Q_vZOnljluebfzx2amMoC5r0waiGlxaoOpvg_ECRSVwAStx8LNuASIBZDkvLZMgAePie_LBKgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-6XB4J2zlAOxCTMiLP6wxgTigAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIs8TC4J2zlAMVzFoABh0WghcI8A0CiA4J2BMMiBQY0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECF6kASCjE4NjI3Nzk2NDIYAbIYCRICsV8YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE&num=1&cid=CAQS0AEABaugffhU8eJAUD7Pv2QenLCWhAUGlP-uFlP7vMjQhzTmn6uGyn4LWrYlTeX2TEGSSHf-ozEcNGx8Uav0XrsnRhuVCJWD_JGPqmAZJEs8PvrMIpSwShKLGD4ZX3H9EBZVgIONLAaXQEFvcXp_rSD4B2e5pJIE0zf84gU9gP3Vcj04e0qXnunKKhUzP7xQC4B9ldX7k8NJAXVCdQvikYAzkjPYrISpDgTjIsoc15nrPrwBkdN8WSTvHOd285HFHP9hP3H-MiOov_Ikpw63TRwAGAE&sig=AOD64_397XFNcglyUdD4vWkd56lTp9_rTA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://sider.ai/apps/lp-chatgpt%3Fsource%3Dgg%26p1%3Dai%26p2%3Ddisplay%26gad_source%3D5%26gad_campaignid%3D20515336720%26gclid%3DEAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CsXPbdNcCasm2C8y1geAPloTeQJ2jpPyCAfblrOjYEWQQASCHifUBYImLxIT0E6ABj9Ge7CnIAQGoAwHIA8sEqgSHAk_QQDrxCdzj0vb0te5Xoa9iDyo4Qevr3DW-NtSFjECk1gFBBd9yUAxigky-QWM9ndDV6v6wPyQSkoMmARykPbpWBov4hZuThDcDsYKPz1LdLkwmnTaWYX1Gf0s7WqFyoFzKAoTvSwYonmh3ELpJ3pCXezGMuhjHew4qTZvgRJsdFPpvUYT691y2PKJwijR8nmMqYj_qckpqm_3mn_K6-3_s1yMvjIi9pI3RnyNAk4GL2hhUEYeHTtc4KsfW5926FKB6Gv0gBl1MiZRGzbsPRvm-Uk7wtMTdu7w7qUWr68lkqP3ty2iGl6Q_vZOnljluebfzx2amMoC5r0waiGlxaoOpvg_ECRSVwAStx8LNuASIBZDkvLZMgAePie_LBKgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-6XB4J2zlAOxCTMiLP6wxgTigAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIs8TC4J2zlAMVzFoABh0WghcI8A0CiA4J2BMMiBQY0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECF6kASCjE4NjI3Nzk2NDIYAbIYCRICsV8YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE&num=1&cid=CAQS0AEABaugffhU8eJAUD7Pv2QenLCWhAUGlP-uFlP7vMjQhzTmn6uGyn4LWrYlTeX2TEGSSHf-ozEcNGx8Uav0XrsnRhuVCJWD_JGPqmAZJEs8PvrMIpSwShKLGD4ZX3H9EBZVgIONLAaXQEFvcXp_rSD4B2e5pJIE0zf84gU9gP3Vcj04e0qXnunKKhUzP7xQC4B9ldX7k8NJAXVCdQvikYAzkjPYrISpDgTjIsoc15nrPrwBkdN8WSTvHOd285HFHP9hP3H-MiOov_Ikpw63TRwAGAE&sig=AOD64_397XFNcglyUdD4vWkd56lTp9_rTA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://sider.ai/apps/lp-chatgpt%3Fsource%3Dgg%26p1%3Dai%26p2%3Ddisplay%26gad_source%3D5%26gad_campaignid%3D20515336720%26gclid%3DEAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE)[Sider](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CsXPbdNcCasm2C8y1geAPloTeQJ2jpPyCAfblrOjYEWQQASCHifUBYImLxIT0E6ABj9Ge7CnIAQGoAwHIA8sEqgSHAk_QQDrxCdzj0vb0te5Xoa9iDyo4Qevr3DW-NtSFjECk1gFBBd9yUAxigky-QWM9ndDV6v6wPyQSkoMmARykPbpWBov4hZuThDcDsYKPz1LdLkwmnTaWYX1Gf0s7WqFyoFzKAoTvSwYonmh3ELpJ3pCXezGMuhjHew4qTZvgRJsdFPpvUYT691y2PKJwijR8nmMqYj_qckpqm_3mn_K6-3_s1yMvjIi9pI3RnyNAk4GL2hhUEYeHTtc4KsfW5926FKB6Gv0gBl1MiZRGzbsPRvm-Uk7wtMTdu7w7qUWr68lkqP3ty2iGl6Q_vZOnljluebfzx2amMoC5r0waiGlxaoOpvg_ECRSVwAStx8LNuASIBZDkvLZMgAePie_LBKgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY-6XB4J2zlAOxCTMiLP6wxgTigAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIs8TC4J2zlAMVzFoABh0WghcI8A0CiA4J2BMMiBQY0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAAECF6kASCjE4NjI3Nzk2NDIYAbIYCRICsV8YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE&num=1&cid=CAQS0AEABaugffhU8eJAUD7Pv2QenLCWhAUGlP-uFlP7vMjQhzTmn6uGyn4LWrYlTeX2TEGSSHf-ozEcNGx8Uav0XrsnRhuVCJWD_JGPqmAZJEs8PvrMIpSwShKLGD4ZX3H9EBZVgIONLAaXQEFvcXp_rSD4B2e5pJIE0zf84gU9gP3Vcj04e0qXnunKKhUzP7xQC4B9ldX7k8NJAXVCdQvikYAzkjPYrISpDgTjIsoc15nrPrwBkdN8WSTvHOd285HFHP9hP3H-MiOov_Ikpw63TRwAGAE&sig=AOD64_397XFNcglyUdD4vWkd56lTp9_rTA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://sider.ai/apps/lp-chatgpt%3Fsource%3Dgg%26p1%3Dai%26p2%3Ddisplay%26gad_source%3D5%26gad_campaignid%3D20515336720%26gclid%3DEAIaIQobChMIycDC4J2zlAMVzFoABh0WghcIEAEYASAAEgKusvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXeP-L1nkKA82c_x5p4XI_kRhwF-Fgv5dMnT6TOxeOTQmQKuoM-D_R0TudX41YCbUvI2LBvWhgNELBAwWY7QpC_F02Kj7C-WIiCNSmiUNjgfPTUFGCVQUQJm1lfjYjUCDAxwh9Sg6Zklu2KPDFdwEotG3vZYqCk92eUAc3m7zVnx9SCuK-DP6Qg9vu0pZYnt3H1inkbevUFe8vLhXxv04jQcdARuzBxjIy5egDuCIQOGc-bzCR5VMdRz5Z6dpTnKqmf1JFZoReXvQHUf9dxi9weCZ8WeoOCkyp5Wfoco1rq6QPEyQl9mvBDSRFJ-1PNsMaGf4abSdjPQGtm7HGPbLIuMlRWZVxOnMAIz4lvwQep7NU_0pqiQYvRuzvvkYJsu8psIIt3u5Qi3Wf63kXrvHIWP3_FKZZfxAeLPMM6Ho3kogThO0f5SbRuFFvIQMpq3mgpEIWrEPF5X7C1xIpZQRubWB8QiRdQDO1iGKCF-coPqh0DtVMYKQebgeeeql_huMjszfRWJNw7zAqcujQU1ybu6PEvbFuxJvKMFhe3cnD3HVams31E9NWYjdene-Y1wPgxLdk-0iyao9boB8rUZJ_urGGuGpHxpAtfHcsqEL2KkJxxAqxe4nMT-tPeaSs8IbJFOPE8ZhOvkw1Q329SEcpooiJXurFj2nqv8QUppWyAWhYte1js7eAULJiVJthew0aODzlVjXv5TLx6IQ-I8zi0DIYbjTquEM4bWSrNu9APvbrwlI9ZDBWsU1kReXmF9ln3kehWYpcd4zuCBoQ58yolJz-TGK1Zu3LKOk3PEk8N16u67yCrNsgcyYianEs2jz32jo0C5shMs2Z5aptkv3laKwLsyaFh4B1pVIntNYgcdUUFnVO8x9p5H9eDiWtKTP422unNrF_HO1cCCJtiG38W4QSfslGMzQTHu2ac3tskepzvG6k3uM-o7TPzj97xp0_c_iwfy61ZRjWFbAfR-SupVqWoX0B4OeTVlhswxnArhJeOnMzya00tLbP0cLpeN2wU2_uZBqWAcsa18q-A1IErNP3Z__cKlJpiu0um0LgCXEuhfgPNy2nNm7n2V50Rx9TNeWU9Fk6-C4P3B_XkpF8gtoji7HYprQ3M4i3u9v66KK5UtsHTx26ga4DjDMsIemiiJJX2bm1K_JP1CjPWms9DvH2Yidw1yM6hSBpMEl1sM3LuHfO9QI5fkRFOqFQdXtWi4dAIetzLYPJKvRPJP2h-u_U_s2acS5zivj53DwjByOlbZ9fZoxywiqd1soIBURIVtZv7AlTmo1vMQu5QADiPQjXZxC7f1mizj1anmvCybpjdAOQ91XGFSoZ9htcPszsUzsH5VQbDfbY6T89TekHoEf92mLIR13lpq8Z9k3m6H25mXv-rQdGxdlzffI9ZQYcYd7ADC6hM0UXduiaLajFkLnJx0byolKcbF854qPQJBLcOqJqqa3FZuztkItvGbAr6TMYXlJCKSHN_4L6cNfgF4G5O4GUoEY8LyjbnqDpFZD_CkVEh9iRm-N8V6_kkMZfmdOEa8yVsx2Bhx4E1sIb2nx2txDMgOydfYf1AS2Cr8f_Y1iop1xuowq8k2-a5pDH-rlChpwWrXzAXy6Pt4EsQQTq1Odo5PY1yGzfAWFHxxh2F3JLE6kDgZpaEr7Gc88FgA7pP282b7LynGYIlqEdcLENv5NzAL-Dxl4YuQSf6Ecu_AFc_rvw-cU10OeO4GFkmkL10CKcouxqoaA3e07tyom2dPeOYNQfDBGdtlfDpOStqWoEbPTZGzBy4EtIHWWytm_iGwb3fChdLUs3MuCBhGYj3DneG9nDpq4F5CR2aKWZtdqD2hwbCoD54UT22ssMC_YeiY-hZQH2uXc5VpgOr2uztDKVheK5xCaEvZzucXr2BWspRYVWm1LHMZq6K2Uq75bP31I3eUCN4vLEvh_XhHZkFREgxjl8fdxTlDfQkixI1fY76uI53LzTChBZD77aDLNsJNEkwKiZPffJhTbvWTAFT6k2g0KVYb2Eh0KdDkQoU7pJHsEfXmOhc6h0wg2KUyFT3Ra6n8RMKJjJKkpefhEZjuVmtXeB4d-Dqmy-4APd0P0XJYy2Y94m-0JJPNt2V0682m5AQl8XyoWVRhAGaqG_X4_UR_Ko5-boqEn9UcTIh5SIGGHJ6whcEnMa4P-WwWaEcFsnjKd2L4rw79yLZFKucrUFMrjSbjwlQeZs-5FRqg2Foz0vXNZApJd-PIMSjJ5mjcKginM2ruWtrHE50qrlkc_YztXELci51lgDYBFwJEW2FyYRrR9Dczc7yw6GuiZ20rBmubY7tIHshcF_lpxoEIMYG5F93LLtDQFQn3UaImXlMPgnlZTA5FBsq0pNP87uNNj8y4d_wWvoGgqhQ7_9UHdBSCOSMTwcJ_i71LT38ZypXXBTmjEXt624nkTuVS1tV6vNLaZRykyIgtcc&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT2tei-iy7UA_TmmlB-Uqr1SkBjEZLeQOidR_P3nCfZUFgl3QAAmLkU7NKUklib4DFzqu5gw5mzJsYlzNpyx_jnTDlY0Q)

The **pthread_attr_init** () function initializes the thread attributes object pointed to by *attr* with default attribute values. After this call, individual attributes of the object can be set using various related functions (listed under SEE ALSO), and then the object can be used in one or more **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3) calls that create threads.

Calling **pthread_attr_init** () on a thread attributes object that has already been initialized results in undefined behavior.

When a thread attributes object is no longer required, it should be destroyed using the **pthread_attr_destroy** () function. Destroying a thread attributes object has no effect on threads that were created using that object.

Once a thread attributes object has been destroyed, it can be reinitialized using **pthread_attr_init** (). Any other use of a destroyed thread attributes object has undefined results.

## Return Value

On success, these functions return 0; on error, they return a nonzero error number.

## Errors

POSIX.1-2001 documents an **ENOMEM** error for **pthread_attr_init** (); on Linux these functions always succeed (but portable and future-proof applications should nevertheless handle a possible error return).

## Conforming To

POSIX.1-2001.

## Notes

The *pthread_attr_t* type should be treated as opaque: any access to the object other than via pthreads functions is nonportable and produces undefined results.

## Example

The program below optionally makes use of **pthread_attr_init** () and various related functions to initialize a thread attributes object that is used to create a single thread. Once created, the thread uses the **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3) function (a nonstandard GNU extension) to retrieve the thread's attributes, and then displays those attributes.

If the program is run with no command-line argument, then it passes NULL as the *attr* argument of **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), so that the thread is created with default attributes. Running the program on Linux/x86-32 with the NPTL threading implementation, we see the following:

: 
  ```
  $  ulimit -s        # No stack imit ==> default stack size is 2MB
  unlimited
  $  ./a.out
   Thread attributes:
          Detach state        = PTHREAD_CREATE_JOINABLE
          Scope               = PTHREAD_SCOPE_SYSTEM
          Inherit scheduler   = PTHREAD_INHERIT_SCHED
          Scheduling policy   = SCHED_OTHER
          Scheduling priority = 0
          Guard size          = 4096 bytes
          Stack address       = 0x40196000
          Stack size          = 0x201000 bytes
  ```

When we supply a stack size as a command-line argument, the program initializes a thread attributes object, sets various attributes in that object, and passes a pointer to the object in the call to **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3). Running the program on Linux/x86-32 with the NPTL threading implementation, we see the following:
: 
  ```
  $  ./a.out 0x3000000
   posix_memalign() allocated at 0x40197000
  Thread attributes:
          Detach state        = PTHREAD_CREATE_DETACHED
          Scope               = PTHREAD_SCOPE_SYSTEM
          Inherit scheduler   = PTHREAD_EXPLICIT_SCHED
          Scheduling policy   = SCHED_OTHER
          Scheduling priority = 0
          Guard size          = 0 bytes
          Stack address       = 0x40197000
          Stack size          = 0x3000000 bytes
  ```

**Program source**

```
#define _GNU_SOURCE     /* To get pthread_getattr_np() declaration */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <errno.h>

#define handle_error_en(en, msg) \
        do { errno = en; perror(msg); exit(EXIT_FAILURE); } while (0)

static void
display_pthread_attr(pthread_attr_t *attr, char *prefix)
{
    int s, i;
    size_t v;
    void *stkaddr;
    struct sched_param sp;

   s = pthread_attr_getdetachstate(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getdetachstate");
    printf("%sDetach state        = %s\n", prefix,
            (i == PTHREAD_CREATE_DETACHED) ? "PTHREAD_CREATE_DETACHED" :
            (i == PTHREAD_CREATE_JOINABLE) ? "PTHREAD_CREATE_JOINABLE" :
            "???");

   s = pthread_attr_getscope(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getscope");
    printf("%sScope               = %s\n", prefix,
            (i == PTHREAD_SCOPE_SYSTEM)  ? "PTHREAD_SCOPE_SYSTEM" :
            (i == PTHREAD_SCOPE_PROCESS) ? "PTHREAD_SCOPE_PROCESS" :
            "???");

   s = pthread_attr_getinheritsched(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getinheritsched");
    printf("%sInherit scheduler   = %s\n", prefix,
            (i == PTHREAD_INHERIT_SCHED)  ? "PTHREAD_INHERIT_SCHED" :
            (i == PTHREAD_EXPLICIT_SCHED) ? "PTHREAD_EXPLICIT_SCHED" :
            "???");

   s = pthread_attr_getschedpolicy(attr, &i);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getschedpolicy");
    printf("%sScheduling policy   = %s\n", prefix,
            (i == SCHED_OTHER) ? "SCHED_OTHER" :
            (i == SCHED_FIFO)  ? "SCHED_FIFO" :
            (i == SCHED_RR)    ? "SCHED_RR" :
            "???");

   s = pthread_attr_getschedparam(attr, &sp);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getschedparam");
    printf("%sScheduling priority = %d\n", prefix, sp.sched_priority);

   s = pthread_attr_getguardsize(attr, &v);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getguardsize");
    printf("%sGuard size          = %d bytes\n", prefix, v);

   s = pthread_attr_getstack(attr, &stkaddr, &v);
    if (s != 0)
        handle_error_en(s, "pthread_attr_getstack");
    printf("%sStack address       = %p\n", prefix, stkaddr);
    printf("%sStack size          = 0x%x bytes\n", prefix, v);
}

static void *
thread_start(void *arg)
{
    int s;
    pthread_attr_t gattr;

   /* pthread_getattr_np() is a non-standard GNU extension that
       retrieves the attributes of the thread specified in its
       first argument */

   s = pthread_getattr_np(pthread_self(), &gattr);
    if (s != 0)
        handle_error_en(s, "pthread_getattr_np");

   printf("Thread attributes:\n");
    display_pthread_attr(&gattr, "\t");

   exit(EXIT_SUCCESS);         /* Terminate all threads */
}

int
main(int argc, char *argv[])
{
    pthread_t thr;
    pthread_attr_t attr;
    pthread_attr_t *attrp;      /* NULL or &attr */
    int s;

   attrp = NULL;

   /* If a command-line argument was supplied, use it to set the
       stack-size attribute and set a few other thread attributes,
       and set attrp pointing to thread attributes object */

   if (argc > 1) {
        int stack_size;
        void *sp;

       attrp = &attr;

       s = pthread_attr_init(&attr);
        if (s != 0)
            handle_error_en(s, "pthread_attr_init");

       s = pthread_attr_setdetachstate(&attr, PTHREAD_CREATE_DETACHED);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setdetachstate");

       s = pthread_attr_setinheritsched(&attr, PTHREAD_EXPLICIT_SCHED);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setinheritsched");

       stack_size = strtoul(argv[1], NULL, 0);

       s = posix_memalign(&sp, sysconf(_SC_PAGESIZE), stack_size);
        if (s != 0)
            handle_error_en(s, "posix_memalign");

       printf("posix_memalign() allocated at %p\n", sp);

       s = pthread_attr_setstack(&attr, sp, stack_size);
        if (s != 0)
            handle_error_en(s, "pthread_attr_setstack");
    }

   s = pthread_create(&thr, attrp, &thread_start, NULL);
    if (s != 0)
        handle_error_en(s, "pthread_create");

   if (attrp != NULL) {
        s = pthread_attr_destroy(attrp);
        if (s != 0)
            handle_error_en(s, "pthread_attr_destroy");
    }

   pause();    /* Terminates when other thread calls exit() */
}
```

## See Also

**[pthread_attr_setaffinity_np](https://linux.die.net/man/3/pthread_attr_setaffinity_np)** (3), **[pthread_attr_setdetachstate](https://linux.die.net/man/3/pthread_attr_setdetachstate)** (3), **[pthread_attr_setguardsize](https://linux.die.net/man/3/pthread_attr_setguardsize)** (3), **[pthread_attr_setinheritsched](https://linux.die.net/man/3/pthread_attr_setinheritsched)** (3), **[pthread_attr_setschedparam](https://linux.die.net/man/3/pthread_attr_setschedparam)** (3), **[pthread_attr_setschedpolicy](https://linux.die.net/man/3/pthread_attr_setschedpolicy)** (3), **[pthread_attr_setscope](https://linux.die.net/man/3/pthread_attr_setscope)** (3), **[pthread_attr_setstack](https://linux.die.net/man/3/pthread_attr_setstack)** (3), **[pthread_attr_setstackaddr](https://linux.die.net/man/3/pthread_attr_setstackaddr)** (3), **[pthread_attr_setstacksize](https://linux.die.net/man/3/pthread_attr_setstacksize)** (3), **[pthread_create](https://linux.die.net/man/3/pthread_create)** (3), **[pthread_getattr_np](https://linux.die.net/man/3/pthread_getattr_np)** (3), **[pthreads](https://linux.die.net/man/7/pthreads)** (7)