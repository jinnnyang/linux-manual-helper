---
title: "ldap_sasl_bind(3): LDAP bind routines - Linux man page"
source: "https://linux.die.net/man/3/ldap_sasl_bind"
---

# ldap_sasl_bind(3) - Linux man page

## Name

ldap_bind, ldap_bind_s, ldap_simple_bind, ldap_simple_bind_s, ldap_sasl_bind, ldap_sasl_bind_s, ldap_sasl_interactive_bind_s, ldap_parse_sasl_bind_result, ldap_unbind, ldap_unbind_s, ldap_unbind_ext, ldap_unbind_ext_s, ldap_set_rebind_proc - LDAP bind routines

## Library

OpenLDAP LDAP (libldap, -lldap)

## Synopsis

```
#include <ldap.h>

int ldap_bind(LDAP *  ld  , const char *  who  , const char *  cred  ,
       int   method  );

int ldap_bind_s(LDAP *  ld  , const char *  who  , const char *  cred  ,
       int   method  );

int ldap_simple_bind(LDAP *  ld  , const char *  who  , const char *  passwd  );

int ldap_simple_bind_s(LDAP *  ld  , const char *  who  , const char *  passwd  );

int ldap_sasl_bind(LDAP *  ld  , const char *  dn  , const char *  mechanism  ,
       struct berval *  cred  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  [], int *  msgidp  );

int ldap_sasl_bind_s(LDAP *  ld  , const char *  dn  , const char *  mechanism  ,
       struct berval *  cred  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  [], struct berval **  servercredp  );

int ldap_parse_sasl_bind_result(LDAP *  ld  , LDAPMessage *  res  ,
       struct berval **  servercredp  , int   freeit  );

int ldap_sasl_interactive_bind_s(LDAP *  ld  , const char *  dn  ,
       const char *  mechs  ,
       LDAPControl *  sctrls  [], LDAPControl *  cctrls  [],
       unsigned   flags  , LDAP_SASL_INTERACT_PROC *  interact  ,
       void *  defaults  );

int (LDAP_SASL_INTERACT_PROC)(LDAP *  ld  , unsigned   flags  , void *  defaults  , void *  sasl_interact  );

int ldap_unbind(LDAP *  ld  );

int ldap_unbind_s(LDAP *  ld  );

int ldap_unbind_ext(LDAP *  ld  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  []);

int ldap_unbind_ext_s(LDAP *  ld  , LDAPControl *  sctrls  [],
       LDAPControl *  cctrls  []);

int ldap_set_rebind_proc (LDAP *  ld  , LDAP_REBIND_PROC *  ldap_proc  , void *  params  );

int (LDAP_REBIND_PROC)(LDAP *  ld  , LDAP_CONST char *  url  , ber_tag_t   request  , ber_int_t   msgid  , void *  params  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CokBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNJWDUwTG5odFpRREZkdEp3d1lkb3JnTkJBGAEiFgjsECDsECgCMAI4AV09Chc_6gECCBko_bqbyvj_____ATD9uptKOAFAAUgAUAESuQcKqgdodHRwczovL3BhZ2VhZDIuZ29vZ2xlc3luZGljYXRpb24uY29tL3Bjcy9hY3RpdmV2aWV3P3hhaT1BS0FPanNzT1NzdkJYM3RWVzRER1NrcVJSWXZPSEVYalBtN1RLeUVQamhYTG1pbU9kMnZ4cGI3Z2Y1bmJpMWhyaDhQcjI2Ym02eXFYak1BN3hIMUpYblBid3hGWVM5SUpxVlZjaTFGZmh0WTBOMDQzUy1ZYXpXSkdjUFJKa2hhU21wVklPT296OHhEcTBQdHEzUkw0eDZsYUlfWjJyT3ZWaHhKamcyOUhXNXdEeFVDT1BoT3I2REd3bXMxUUVuUjV6blNsck03MlFubVg2d001aEVRTFdaV2lJYTgmc2FpPUFNZmwtWVJCWGxBZ0w5VkpyVl9KMWVmQ3J2NFZ6SHlzV2JHTllmUzc4RHhKcVo4cGNjZFFlVWFhMXNEZHFzQjVnR0ZGNDJZWm80NFR4cG90OHJ2UEoxTDhTTE9NN3UtM3R1MmFoOFFJUkpvRGEtNFQ1Tk1lc1k2Mk1ydmE0WTlNUDNqRXl3MmFnZFROa2JycFV2dFkzNERNMm5EbHFYWG42VmE4RGliTldhcmtTMlIwQUFIRUxOZk5EYm9HSm5YdEEyYmFGX3l2OWFuTVpOUVQ5WmFBajE4V2ViREctQzYwemdvZnpucC1EdWd1bHZCWERmSUVrN0xLZWljekdzakstSmttOHFpVHdNSE04eHRvS0N3RU9mMllab3kwVFFwQlRkQWs3RnRuZWJtbHNtSFVHVkZXT2g1SXZKbTAzSGJybERsVzNTbG9iRnlpQXcmc2lnPUNnMEFyS0pTekxBeFhQUzRUTWliRUFFJmNpZD1DQVFTMGdFQUJhdWdmZUZWSEttTXRMSmEyYXhOd2swRWdpcWVqcy1tOU03TkZZU0ZZVklrUk56TkxBSjVfWlNMNHhUTFpTY3BKdnJ4cXlWSUJzQ000WTZrVUh1eTJKY2lxbkNPWUdwY05BeXZnTjF6bjBicnVmdnlaWmxqTkEtcVFTcWpwbmFhUld2a0hCY2pqSVpZMjdWU2JiMG5wcVdwWmdtbmZWY1ExMXNOZTZ0bHdkQ015dm45YTN3ZDd6LTFzUV9hdngwQVRsWXBFQ1U2WEkwSG9zdHN0WV9YU1d5Uk51T3dyU2hLVkVrcGNickE1eU1MNzVMU3g0UEJNNFpvemZ1R2lYak53Nk0zcC1iN0sxcnBEQTVNLXZFVWZONFlBURIAGgAgASgAMAQ4ABoeChpDSVg1MExuaHRaUURGZHRKd3dZZG9yZ05CQRAF" data-ifc="[[["5,5,5,5",null,null,2]]]" id="noir-square" lang="zh-cn" data-creative-load-listener="">[日本独享5M  
带宽，仅需25元](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CcPdc3yoEasWNLNuTjeYPovG2IJ6kqvyGAZi7h6HzE5rdutyODhABIIeJ9QFgnQGgAeOnx9IDyAEBqQLmRWZee8KDPqgDAcgDywSqBNoBT9CuvGPD2Y5o8V7aR1CVzkYhpsuHh8eAbblXsgCkI0GhT_rgmH3OuoVBokPaR88_pY1XNoGk8SZNuHuckGhQKobaEDXVDVQI-QYFvmzJE6PTsCBgsOChWL_S62SG2PrEe09aoliwN8o6sM4ghTW6hP-OGH9DBJsHHrpiFUJOycz5AGYLr_jH72NYLD4vvT0ENJTIWvLhEjOpXy7QVeJjI2VGvdC8oMTs_nVFI3AvJ-2S0rKNgCGJklt_RY09oBIPyOKM5lDhqgx1GvuGt2hpRf1GVngJYu3qOebABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKPkz7nhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCIX-0LnhtZQDFdtJwwYdorgNBPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQM_9AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE&num=1&cid=CAQS0gEABaugfeFVHKmMtLJa2axNwk0Egiqejs-m9M7NFYSFYVIkRNzNLAJ5_ZSL4xTLZScpJvrxqyVIBsCM4Y6kUHuy2JciqnCOYGpcNAyvgN1zn0brufvyZZljNA-qQSqjpnaaRWvkHBcjjIZY27VSbb0npqWpZgmnfVcQ11sNe6tlwdCMyvn9a3wd7z-1sQ_avx0ATlYpECU6XI0HoststY_XSWyRNuOwrShKVEkpcbrA5yML75LSx4PBM4ZozfuGiXjNw6M3p-b7K1rpDA5M-vEUfN4YAQ&sig=AOD64_0rjyoeANRbPytaofXsfESsJ5AIMA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CcPdc3yoEasWNLNuTjeYPovG2IJ6kqvyGAZi7h6HzE5rdutyODhABIIeJ9QFgnQGgAeOnx9IDyAEBqQLmRWZee8KDPqgDAcgDywSqBNoBT9CuvGPD2Y5o8V7aR1CVzkYhpsuHh8eAbblXsgCkI0GhT_rgmH3OuoVBokPaR88_pY1XNoGk8SZNuHuckGhQKobaEDXVDVQI-QYFvmzJE6PTsCBgsOChWL_S62SG2PrEe09aoliwN8o6sM4ghTW6hP-OGH9DBJsHHrpiFUJOycz5AGYLr_jH72NYLD4vvT0ENJTIWvLhEjOpXy7QVeJjI2VGvdC8oMTs_nVFI3AvJ-2S0rKNgCGJklt_RY09oBIPyOKM5lDhqgx1GvuGt2hpRf1GVngJYu3qOebABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKPkz7nhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCIX-0LnhtZQDFdtJwwYdorgNBPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQM_9AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE&num=1&cid=CAQS0gEABaugfeFVHKmMtLJa2axNwk0Egiqejs-m9M7NFYSFYVIkRNzNLAJ5_ZSL4xTLZScpJvrxqyVIBsCM4Y6kUHuy2JciqnCOYGpcNAyvgN1zn0brufvyZZljNA-qQSqjpnaaRWvkHBcjjIZY27VSbb0npqWpZgmnfVcQ11sNe6tlwdCMyvn9a3wd7z-1sQ_avx0ATlYpECU6XI0HoststY_XSWyRNuOwrShKVEkpcbrA5yML75LSx4PBM4ZozfuGiXjNw6M3p-b7K1rpDA5M-vEUfN4YAQ&sig=AOD64_0rjyoeANRbPytaofXsfESsJ5AIMA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CcPdc3yoEasWNLNuTjeYPovG2IJ6kqvyGAZi7h6HzE5rdutyODhABIIeJ9QFgnQGgAeOnx9IDyAEBqQLmRWZee8KDPqgDAcgDywSqBNoBT9CuvGPD2Y5o8V7aR1CVzkYhpsuHh8eAbblXsgCkI0GhT_rgmH3OuoVBokPaR88_pY1XNoGk8SZNuHuckGhQKobaEDXVDVQI-QYFvmzJE6PTsCBgsOChWL_S62SG2PrEe09aoliwN8o6sM4ghTW6hP-OGH9DBJsHHrpiFUJOycz5AGYLr_jH72NYLD4vvT0ENJTIWvLhEjOpXy7QVeJjI2VGvdC8oMTs_nVFI3AvJ-2S0rKNgCGJklt_RY09oBIPyOKM5lDhqgx1GvuGt2hpRf1GVngJYu3qOebABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKPkz7nhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCIX-0LnhtZQDFdtJwwYdorgNBPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQM_9AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE&num=1&cid=CAQS0gEABaugfeFVHKmMtLJa2axNwk0Egiqejs-m9M7NFYSFYVIkRNzNLAJ5_ZSL4xTLZScpJvrxqyVIBsCM4Y6kUHuy2JciqnCOYGpcNAyvgN1zn0brufvyZZljNA-qQSqjpnaaRWvkHBcjjIZY27VSbb0npqWpZgmnfVcQ11sNe6tlwdCMyvn9a3wd7z-1sQ_avx0ATlYpECU6XI0HoststY_XSWyRNuOwrShKVEkpcbrA5yML75LSx4PBM4ZozfuGiXjNw6M3p-b7K1rpDA5M-vEUfN4YAQ&sig=AOD64_0rjyoeANRbPytaofXsfESsJ5AIMA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE)[奇异互动](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CcPdc3yoEasWNLNuTjeYPovG2IJ6kqvyGAZi7h6HzE5rdutyODhABIIeJ9QFgnQGgAeOnx9IDyAEBqQLmRWZee8KDPqgDAcgDywSqBNoBT9CuvGPD2Y5o8V7aR1CVzkYhpsuHh8eAbblXsgCkI0GhT_rgmH3OuoVBokPaR88_pY1XNoGk8SZNuHuckGhQKobaEDXVDVQI-QYFvmzJE6PTsCBgsOChWL_S62SG2PrEe09aoliwN8o6sM4ghTW6hP-OGH9DBJsHHrpiFUJOycz5AGYLr_jH72NYLD4vvT0ENJTIWvLhEjOpXy7QVeJjI2VGvdC8oMTs_nVFI3AvJ-2S0rKNgCGJklt_RY09oBIPyOKM5lDhqgx1GvuGt2hpRf1GVngJYu3qOebABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKPkz7nhtZQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCIX-0LnhtZQDFdtJwwYdorgNBPANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAABQM_9AEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE&num=1&cid=CAQS0gEABaugfeFVHKmMtLJa2axNwk0Egiqejs-m9M7NFYSFYVIkRNzNLAJ5_ZSL4xTLZScpJvrxqyVIBsCM4Y6kUHuy2JciqnCOYGpcNAyvgN1zn0brufvyZZljNA-qQSqjpnaaRWvkHBcjjIZY27VSbb0npqWpZgmnfVcQ11sNe6tlwdCMyvn9a3wd7z-1sQ_avx0ATlYpECU6XI0HoststY_XSWyRNuOwrShKVEkpcbrA5yML75LSx4PBM4ZozfuGiXjNw6M3p-b7K1rpDA5M-vEUfN4YAQ&sig=AOD64_0rjyoeANRbPytaofXsfESsJ5AIMA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIhfnQueG1lAMV20nDBh2iuA0EEAEYASAAEgJkGvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWoPAvWHzWvDCvdFLjisW5HBwoz3gJzNsssTtsR4PfQfTr-5lYaPvst5c2BVsUvSEcbP4mVvFN-I_wDKkFKkOIBQpH0hVrYfP9MgIsfLe5gFyr7I37sBb2uCgxDkQXPyw1aUaNvPXmP5PxBaoNFbnYWzfmulLq1RSnmZip-_7HYA8YHWfQLxqMP0dSRBKh-5QLL-Cy9Ai-NNqB7n-21dtHFZjhNBuZ4AQvvtmqhUdiKlKELFqE1tbZkFKacLJcnDdQzsniknqGi0RjIoFOx_-bZubXJI8NXusTDBCE7xnf1yguFL0cbG0Ly-HQX7XtKMoULwywkKcaPhket5iuUJbMOd4l3oTs2DxOnYy_VIHEkh2w-uDsRkk8kVCi7izfC6KOq-t4EGIxYJwWBQPmBYfJMMB4KZeWRRom5eqXDzc0uK2QIKHFjYzGqrKiWQO66D-PLG2enDCy9gnpEkWQ1JpGe38uTAxFfs47eK222QtvvxszZjYdLB-loBuPRHuMmxDeQUOIjlf2z1dIGTh3tGZWHSUd_cYCGQPvR1sFA3-Vl0pa0TAm3vsC8iwbAWkrD5pungzEUfCDTliwDJ5GzcthV0ZOSM015TzO46cyxxZTVasHnlwFOkA5ovs9646TDiMl1-9KhtKiiBeGXT2FqDJBDJWwZT9CfbshQbCiYS77WRxHlf8CIHUDL2f_6758bRSFEfRpr4COwup7oVCaP81VwYUmREtzORUoPIw74KYnReaHI7Qtw986FQbFZb_vwsYbDohK2WKG9blXoksp_Njn5xzeS_0c1ud81FKoovmQws10iRZuL8I42MrJIC6G7F27njitZB6RZ_EDV6aFLtJBjlVvIr1t7ANS6tKjOOHiJ9-ll53kGA930bGQMgtqoc8IQAG1Zsidg8P-9i6BjValfyekXMj9ZEaa7JEovkspe2l9GkUT9tQmS0Sq6yhFGp-5F60U_UEngtuIx_cMGKITnnC24hr7Isj5QUrmk9GviIO_E-8Z2JDvmKjDRMp3QM5cgxtIhm55XOzVapvn7gP7WoQI1Bxo-Gehc6-S2DNR4SK4IZad7UutfuZ_qsa-m-gZ95u0axxJqOdwzQa7-0VaCFl8Qg0ke4PA--PszkIQg2oGibgLSNSh_3xue3Ldo_liZ7jX2My2jjh5mUzc2gUU-8DmVPStF3T_i-Bdzw8RXKtApg5SYXczExGRd4Sko-XZR5mwGJTEf2-x8bsRQuxpc8XJs6yFhJbW8qJK69BzHZsGLpv1IshkUAO0x1T8a3hzeT0ZywOJ1n-hxXp0AMOyazTZnamaUxGksMuc0WaUxpG2_6p7RQfVW82i13N1tubtREyMsHfipHchNKcvbuQCSK0BebsoyRojFyb2grKW3E0EoM5kcOxwM_qOVpDlpe70y2dzDciuOm7T-ilgO0L9C-kIz5fTo8DXu_q0duqUST1099cL7-gI1NiFXm8u9mOA4RIncW44k6lPaAYFoT0156MBlsqbYD8UnqKEyfR4DQkiO0rwq6ApJpURdBjWTwmhxTkYzx4w9K9gN7oK3TCVTspK-cXhkqLAgns831UrVNBL0H7FPXvYpcTXeYyelSS9G5VI14OEOD9cceqtVYh-wPXih8lZTfwG87k_qC_BVwKKvVAVv_iImGz5HNEbYD6myH4RNmFWGt-dwnnLcyOGuEiGhNmyLQvfWwf-cUFvZVrjBF7gp0G1UPrpyDOevCfctazJIji-ncVnQjt46d2rYlQ89QJYzCVFvlul9futQ6OhzeaXkecmX8IUSnZQ8Uvtxvm0WzDNcp0LdaKG3VaiX7O32pjgF2vi45LPWj0qdLIgOblHVDojjOyDirFSAmsz5OM_Ae4SejlzkrFTbBVJA3Bn6-Zd9v0X2vSTxOX1V9VVBFmtOBCyrigJ6uh-jPziau9AYS_j_sTqYDvi0Iaab31F5xunPEX0PS68QdSFb9ONq6POGrWxsKkIT_6g7zE31atF7BdYYDN5TOyIW5zLfyFUlyj0sVd_aA4iqhm3Jyz4B3p_wV1vEDwS71cUpqJ0LTg-7AdJO103uFx3xmvlPzeV7E5G2Q2xTXhEvvxKWAPDAXFuo9J1u3RdmmWFdkX8CBiL7QNRrYX4fUgQW56SzF1bTk5GkpvkwDv_Lte7cE22xwO1hTyoinIkC0ZQ6Qb9XlXZqslYg54JXVNH686UR6ntGwRyCY2tWyOrTurkjN3M1wt11K2ZGxJ_-0WKF-IAVXeUWqxFrmLgvsU3ocCfd96gykDCuOwYkENmbqUjpAZyrik127fXka9-_JRUlbW_XrHJdXM02jw17YHsBlEbvj8KdHWWXq-eIM_oNdAu2M8JK3J1JwMC0R7GF8jmWO0yqLLSlZ4I8hsOaSSVPrvMoEzzRbcXLQJOHyrC8kg&opi=122715837)

These routines provide various interfaces to the LDAP bind operation. After an association with an LDAP server is made using **[ldap_init](https://linux.die.net/man/3/ldap_init)** (3), an LDAP bind operation should be performed before other operations are attempted over the connection. An LDAP bind is required when using Version 2 of the LDAP protocol; it is optional for Version 3 but is usually needed due to security considerations.

There are three types of bind calls, ones providing simple authentication, ones providing SASL authentication, and general routines capable of doing either simple or SASL authentication.

**SASL** (Simple Authentication and Security Layer) that can negotiate one of many different kinds of authentication. Both synchronous and asynchronous versions of each variant of the bind call are provided. All routines take *ld* as their first parameter, as returned from **[ldap_init](https://linux.die.net/man/3/ldap_init)** (3).

## Simple Authentication

The simplest form of the bind call is **ldap_simple_bind_s()** . It takes the DN to bind as in *who* , and the userPassword associated with the entry in *passwd* . It returns an LDAP error indication (see **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3)). The **ldap_simple_bind()** call is asynchronous, taking the same parameters but only initiating the bind operation and returning the message id of the request it sent. The result of the operation can be obtained by a subsequent call to **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3).

## General Authentication

The **ldap_bind()** and **ldap_bind_s()** routines can be used when the authentication method to use needs to be selected at runtime. They both take an extra *method* parameter selecting the authentication method to use. It should be set to LDAP_AUTH_SIMPLE to select simple authentication. **ldap_bind()** returns the message id of the request it initiates. **ldap_bind_s()** returns an LDAP error indication.

## Sasl Authentication

For SASL binds the server always ignores any provided DN, so the *dn* parameter should always be NULL. **ldap_sasl_bind_s** () sends a single SASL bind request with the given SASL *mechanism* and credentials in the *cred* parameter. The format of the credentials depends on the particular SASL mechanism in use. For mechanisms that provide mutual authentication the server's credentials will be returned in the *servercredp* parameter. The routine returns an LDAP error indication (see **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3)). The **ldap_sasl_bind** () call is asynchronous, taking the same parameters but only sending the request and returning the message id of the request it sent. The result of the operation can be obtained by a subsequent call to **[ldap_result](https://linux.die.net/man/3/ldap_result)** (3). The result must be additionally parsed by **ldap_parse_sasl_bind_result** () to obtain any server credentials sent from the server.

Many SASL mechanisms require multiple message exchanges to perform a complete authentication. Applications should generally use **ldap_sasl_interactive_bind_s** () rather than calling the basic **ldap_sasl_bind** () functions directly. The *mechs* parameter should contain a space-separated list of candidate mechanisms to use. If this parameter is NULL or empty the library will query the supportedSASLMechanisms attribute from the server's rootDSE for the list of SASL mechanisms the server supports. The *flags* parameter controls the interaction used to retrieve any necessary SASL authentication parameters and should be one of:

LDAP_SASL_AUTOMATIC
: use defaults if available, prompt otherwise

LDAP_SASL_INTERACTIVE
: always prompt

LDAP_SASL_QUIET
: never prompt

The *interact* function uses the provided *defaults* to handle requests from the SASL library for particular authentication parameters. There is no defined format for the *defaults* information; it is up to the caller to use whatever format is appropriate for the supplied *interact* function. The *sasl_interact* parameter comes from the underlying SASL library. When used with Cyrus SASL this is an array of **sasl_interact_t** structures. The Cyrus SASL library will prompt for a variety of inputs, including:
SASL_CB_GETREALM
: the realm for the authentication attempt

SASL_CB_AUTHNAME
: the username to authenticate

SASL_CB_PASS
: the password for the provided username

SASL_CB_USER
: the username to use for proxy authorization

SASL_CB_NOECHOPROMPT
: generic prompt for input with input echoing disabled

SASL_CB_ECHOPROMPT
: generic prompt for input with input echoing enabled

SASL_CB_LIST_END
: indicates the end of the array of prompts

See the Cyrus SASL documentation for more details.

## Rebinding

The **ldap_set_rebind_proc** function() sets the process to use for binding when an operation returns a referral. This function is used when an application needs to bind to another server in order to follow a referral or search continuation reference.

The function takes *ld* , the *rebind* function, and the *params* , the arbitrary data like state information which the client might need to properly rebind. The LDAP_OPT_REFERRALS option in the *ld* must be set to ON for the libraries to use the rebind function. Use the **ldap_set_option** function to set the value.

The rebind function parameters are as follows:

The *ld* parameter must be used by the application when binding to the referred server if the application wants the libraries to follow the referral.

The *url* parameter points to the URL referral string received from the LDAP server. The LDAP application can use the **[ldap_url_parse](https://linux.die.net/man/3/ldap_url_parse)** (3) function to parse the string into its components.

The *request* parameter specifies the type of request that generated the referral.

The *msgid* parameter specifies the message ID of the request generating the referral.

The *params* parameter is the same value as passed originally to the **ldap_set_rebind_proc** () function.

The LDAP libraries set all the parameters when they call the rebind function. The application should not attempt to free either the ld or the url structures in the rebind function.

The application must supply to the rebind function the required authentication information such as, user name, password, and certificates. The rebind function must use a synchronous bind method.

## Unbinding

The **ldap_unbind()** call is used to unbind from the directory, terminate the current association, and free the resources contained in the *ld* structure. Once it is called, the connection to the LDAP server is closed, and the *ld* structure is invalid. The **ldap_unbind_s()** call is just another name for **ldap_unbind()** ; both of these calls are synchronous in nature.

The **ldap_unbind_ext()** and **ldap_unbind_ext_s()** allows the operations to specify controls.

## Errors

Asynchronous routines will return -1 in case of error, setting the *ld_errno* parameter of the *ld* structure. Synchronous routines return whatever *ld_errno* is set to. See **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3) for more information.

## Notes

If an anonymous bind is sufficient for the application, the rebind process need not be provided. The LDAP libraries with the LDAP_OPT_REFERRALS option set to ON (default value) will automatically follow referrals using an anonymous bind.

If the application needs stronger authentication than an anonymous bind, you need to provide a rebind process for that authentication method. The bind method must be synchronous.

## See Also

**[ldap](https://linux.die.net/man/3/ldap)** (3), **[ldap_error](https://linux.die.net/man/3/ldap_error)** (3), **[ldap_open](https://linux.die.net/man/3/ldap_open)** (3), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3), **[ldap_url_parse](https://linux.die.net/man/3/ldap_url_parse)** (3) **RFC 4422** ([http://www.rfc-editor.org](http://www.rfc-editor.org/)), **Cyrus SASL** ([http://asg.web.cmu.edu/sasl/](http://asg.web.cmu.edu/sasl/))

## Acknowledgements

**OpenLDAP Software** is developed and maintained by The OpenLDAP Project <[http://www.openldap.org/](http://www.openldap.org/)>. **OpenLDAP Software** is derived from University of Michigan LDAP 3.3 Release.

## Referenced By

**[ldappasswd](https://linux.die.net/man/1/ldappasswd)** (1)