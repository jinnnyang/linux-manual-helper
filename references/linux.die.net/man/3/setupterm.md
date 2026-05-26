---
title: setupterm(3) - Linux man page
source: "https://linux.die.net/man/3/setupterm"
---

# setupterm(3) - Linux man page

## Name

**del_curterm** , **mvcur** , **putp** , **restartterm** , **set_curterm** , **setterm** , **setupterm** , **tigetflag** , **tigetnum** , **tigetstr** , **tparm** , **tputs** , **vid_attr** , **vid_puts** , **vidattr** , **vidputs** - **curses** interfaces to terminfo database

## Synopsis

```
#include <curses.h>
#include <term.h>

int setupterm(char *  term  , int   fildes  , int *  errret  );
int setterm(char *  term  );
TERMINAL *set_curterm(TERMINAL *  nterm  );
int del_curterm(TERMINAL *  oterm  );
int restartterm(char *  term  , int   fildes  , int *  errret  );
char *tparm(char *  str  , ...);
int tputs(const char *  str  , int   affcnt  , int (*  putc  )(int));
int putp(const char *  str  );
int vidputs(chtype   attrs  , int (*  putc  )(int));
int vidattr(chtype   attrs  );
int vid_puts(attr_t   attrs  , short   pair  , void *  opts  , int (*  putc  )(char));
int vid_attr(attr_t   attrs  , short   pair  , void *  opts  );
int mvcur(int   oldrow  , int   oldcol  , int   newrow , int  newcol  );
int tigetflag(char *  capname  );
int tigetnum(char *  capname  );
char *tigetstr(char *  capname  );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-google-av-itpl="22" data-google-av-metadata="la=0&xdi=0&" data-google-av-naid="1" data-google-av-override="-1" data-google-av-rs="2" data-google-av-slift="" data-google-av-ufs-integrator-metadata="CpoBCjltb2RlbF9wZXJzb25fY291bnRyeV9jb2RlX0NOX3BlcnNvbl9yZWdpb25fY29kZV80MzRlLmpzb24SGkNOUEpwTENOczVRREZlVUdSQWdkejh3SEFRGAEiJgjsEBDVnQEYs6A9IPiOtAQoAjACOAFdzcxMPeoBCAhkGB4gCigFKJa0_vX7_____wEwlrT-9QM4AUABSABQARLoEArZEGh0dHBzOi8vcGFnZWFkMi5nb29nbGVzeW5kaWNhdGlvbi5jb20vcGNzL2FjdGl2ZXZpZXc_eGFpPUFLQU9qc3ZwOTRnVG8xbnp6OXFwVUktOFp1OVdEaUY3Zk9ZbnNIQzB0MHdmaGY4Z254UG1Kb01HeC0tR1BDRnpHYnc5UU1acm0xMzhpRy1aNmRBYkN2djBpLXNQaWI4d1ZsWHQ4RjVweDZvWENRejlOSHQ1ZmI3TEloX1kxMEwyVWJ1T3VuUVhIbzRsb0VIckVaMnQ2Mnpfa196VXNCOTRhMTFTSWRvdFQ1TXpIS0c0Ylpla01selF6eC1Ba0RUQ2tLSV9kb2pSYjYyc0QtUkNqcy1MVGxPTFVsM25iM3MyYUVMUW1rT1NrSHp3cVptNnJVdGVCNjdrV3FvNTlyZ0VqbGNaR3dhX3IyMnB6TWFuelUzM001eENMcnhCclhPRmJTdjgzd2RZWkU4VUFJNlVlLVZQT2hhQ2ZzY1drbklaekVDdHpxX0tDdTBmSkFUU2NCZmpacEotdlJkVXp1V2tYUHFycXZ5Q2M1dzB3REl2Y3pkMUtQZUk2U1F0VG5EMGFjYW9CRXhXZnpmVVZjbVRSdXByNndoYV8tNmpTY01ZYnFJOTd0eXZmQXZCLWxTS1l4aEU0NEYwaU9WWHFRajJxTU1fOTF1bHZzdnJDR2NIRWh0S2dUdXpZaXRlWV9FeUs4YkViNVBwS2N2UXV0R3dIbmNWM1czWEF1a3dKUjRkTklqV2RWMlR3VXktN3NPNXNOQ1hybGxCUjVPUmxTUkdadC1XQmo3dEhpTDIxRkxBVVhtLXRQQ0JoM1VsR1NuVHdxVWxxM3ZfY1Fud3FBb2dHcllhQzFTQWdBajQyWGQzNkQ0YWl2TEZ2Wjg2QzhlM3luVGlGa1NaZ2E5WWN0a1ZhVDY2THNRMGJJTVBEaFlVWkFYSjVCa3I1eDRnN3J4QTlzeUlGN1Z3XzNhc1ZnTXc4djF2b0NqWmtnWVpPNXpkaGthcTd5WHppV3h0azZteWp4UU5XZXUxaTlSSjlZQXhqVEROTDBHQi16RERseGlaRDh6eV9hVFBaOGVQbmpDd015TjVFQmIxOWg3elVDZTl2dm8xU1g5RzVwRGRnUllOS3dQUGNjU01nS2xGbE81dDNQY0ZtLW12Z1YxX1VWajR2NDRoNFY0d3NXTS1zU3RlOG5CTll0d2p6Vm1zWDJzbkh3dXpGRFhJNDY5U200bHFwUUNTMTlHOGI2MU1GbC1hVm9HbXpQbEJnZE9FX3dFOG5lQnJVZk1tS2U3U1B0eURoMTNyaFlEVGUxamxXdkNBOURSTmxnbTJFOHlBRXh6d0VxU2p2b2xMclJsV1RXUUNYZUQyYTZmUTV2dnJZazBvUkVxbDZZQ2FQdzhvV2ZycVR2TUIwS3lmS19UMjA5b1lPOTlybzdPdmhhT05saDRsQy1WTjI4Mnp5am1udG1RaVRXSlpkSVY5cEV0VjFFbTJkSGlQOERIQjR2amdNTDRNaFF5UldmdGhTZWRKNkJINkFPd25mTHUtTDRfOXBrTXMxcjQ5bG00eGMzQ3lLblg0dEdxanM4ZXVNenFRTnRZZUNZUl93U2N4RUYxQ3dTWGJ4ZUZzTXc5dXNqWmNKUHg3TUpDZy1YT0VZLUlGOHlMU3BBdGc3elR1TndJX0YyWmd1NGZHVGlfZGttWEVrMkJvSnlaWVRaU01rNGFHdC14YnZXWnQ4dlNWSVlOMGVaa2JmQ2Z0RVNYOVVkMm05dXZuRm8wMEtqZXU5aW1fSHlXZ1R1eUZJTnByV1NlNXFfTER5eVJpQmVKZlF3NUxyUk1UVnJrR2lKcGF3N3dEYVE5QU45dHNOUnpRQTJsbndoT1YtMU9NLUZjT0tRX1BSNDRKelhfdzNQZDhmNi1DZzBreFpONkh3RU8wZDRFdiZzYWk9QU1mbC1ZU01mdXE4M0c5dDFWaUpfbEd4MUM3TjVzVHdqLU9lZzhxUTlwWmpBNkwzOTlpazBpd0NNQWwzUFpNcFpnZU9MYU9ZX0hRNTFmUTAwM0lWZ3RKaVNQb3VCX0tXbnUtc0FLb3gtR3lIcUtWSmRxejI1MXdoeUhQZG5TcVBNZkJVcW9LcHJFZk0ycnp3Y3pVTXNQMVpfUnJYTWkydjhkeWdwVHdicTJHejlZYW5EbWdXRXc5dDgyX1lrT1hReGQ2Y1kta2ZBdUF4b1lsU3NEZTB5RUpMX3NmUEpjZTNkZUdiSUpFY3lmeFk1b1hDa3BEaFJmdTctbEx2eDh5VHBmbTlnVE0xM1piX2sxcXlpdTRlZUhCRlBxRU5ONWVPeWdWT3ZIemp5TTFjZDlhc1ctX21Dd3FfcTBzU3V5M0hBTTRXbEJyZ0J4WmdvWENZZ0VYZWhrM0lQMXdqQmcmc2lnPUNnMEFyS0pTekREM0tjVm00ZzI0RUFFJmNpZD1DQVFTMFFFQUJhdWdmVWdvSGlraG5Wa1lscHFtNk9kY2pKSjZVdC1mNUFmQzZWU0Q2UTJLZm1td1VJX0xtanlQdmMwOGVFaFIyN2lMeTc3VjE5cnhfZGh5NUdqSTBZV05SQ3B5SVVJS3IxazYyN21QeTBSLU9QTGJpWWlLVXlSVHVYNXBvRFRkOFc5cFJ1eWNSTl9wUTJBZTN4ODFpZmZNN1Vrc3lpRzJsRHhqcTQ3VGI2eXo4V2JYSk80Um9zaEN0ZnNfX0NMYmVkdnBMZ3kzNWlnaHktM2UzVlEtdl9UbHRjUHhvRndQUzRMTlA5Vl9scnV1cGJuR1pQc1dmQXRsSWN3alVFZFZlbDV3T01TRmRLbmJ2Vjd6SjBZcDBCZ0ISABoAIAEoADAEOAAaHgoaQ05QSnBMQ05zNVFERmVVR1JBZ2R6OHdIQVEQBQ" data-ifc="[[["5,5,5,5",null,null,2]]]" id="square-editorial" lang="zh-cn" data-creative-load-listener="">天翼云天翼云[天翼云](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[OpenClaw一键  
部署，开箱即用](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[天翼云-安全隔离版OpenClaw部署服务,低  
至8.8元/月](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[查看详情](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CqSo0SMYCatOFBOWNkPIPz5mfCJ7hys6GAZnKqZnFFdrZHhABIIeJ9QFgnaHfgdgFoAGc_JjWQsgBAakCdUZ2UKe_gz6oAwHIA8sEqgTlAU_QmizRDkqFQWgCH6lVZ_RnJANX1NoZ0Eesw4F6wyBwy9TwEYdSxrsQB_KZmvlmY-83z_HGR85KwvdNg1D1yHnqfyuBmoey_4IZY48nP1IqEBW_iBDOe3mcKSm9nQyxCC2u_Lm7PNmvLqGh3COLsKhZCqbDKo_6oZ63ksE5TqBI749lKZBFNdypbfXQakUyJ-yaeQWTHLm33SDEMZbCkOHypW4pkjzU3i4hYEAqKuGsRkjOu77EnBuyIo4EKyGvAFy7XmWJy-iqxntM_tPRByXC6ymjfJMcthafU-UlEcmGFVEugG7ABPPji-_eBYgF7ev7jViAB5y06bUdqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljdraSwjbOUA7EJlcfTLMjJ80eACgGYCwHICwGqDQJDTsgNAeoNEwjBzqSwjbOUAxXlBkQIHc_MBwHwDQKIDgnYEwOIFALQFQHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAAOzzQBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgBIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE&num=1&cid=CAQS0QEABaugfUgoHikhnVkYlpqm6OdcjJJ6Ut-f5AfC6VSD6Q2KfmmwUI_LmjyPvc08eEhR27iLy77V19rx_dhy5GjI0YWNRCpyIUIKr1k627mPy0R-OPLbiYiKUyRTuX5poDTd8W9pRuycRN_pQ2Ae3x81iffM7UksyiG2lDxjq47Tb6yz8WbXJO4RoshCtfs__CLbedvpLgy35ighy-3e3VQ-v_TltcPxoFwPS4LNP9V_lruupbnGZPsWfAtlIcwjUEdVel5wOMSFdKnbvV7zJ0Yp0BgB&sig=AOD64_3f2GiC1pfSWFKo4Jk-ENeXfJuuCg&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.ctyun.cn/act/OpenClaw%3F%26track%3Dsource_googleGDN-medium_cpm-content_se1557149%26gad_source%3D5%26gad_campaignid%3D23651612141%26gclid%3DEAIaIQobChMI08mksI2zlAMV5QZECB3PzAcBEAEYASAAEgLTY_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWMgZOGm5Q7q_4pPMlPyLjBv38_Kz_J48TnANPQobhBzOHMUnnN9u9BEtBwch_cAe5A59k714HyeSoKKF-t4JkJmeb51KMOwjx-zS-hMv3hN4R90k0IZrC93UfYOu7yinE-XIkaUi44AfTFq50ZI-zio614TH3ZlIzAcTcQH_aph52CM5u72IRKyoWIBnqSLhJNv4QzuMBZkAJQ4KiJ4fJ5u1sWCzCuvuAtQrTD6Awb8mFy3YWy4gp4Oo62Jy52-5_Ys_lmO9-WggbhA47lFLwa0rTCAfRj2dtoLADsmG-rJLRv-B-epFkYemgf6cWxGvAhT0H-vCpkme11pm8bzagPy4k2e5SjwPT0nJatTQMBbfA-DmihGCBnHgFDH9JKW3dF2WOZLjf8GvzAtATem0N9hJ-IE1ymbfdLrIr9_F5g1OzfHBy97DphnQhnL4tFgZAuM31U9Hd54j3j9c2saUF9ANIDGmmeLwUCiyY6bk7gQlcxFCFm6_wf2SeoVQaAw0XfLfXASpCraYcKIl6C0Syq21ETWKdUGFxi0Ncz8WE81WT-Wt3OC1YU9dBwlJLuhMj94u2Hjl9EJ0d55VBdhGlQXhms4LbQLsm_EqpgLXjczE4UAQku2n10cE4IVqOI3CgDm3jydpAbWj9Ip7UEsplLUBTNT31jgWvmLEbON744-bL83QAttU2EGTFeQG4kox6dVoMKRgPigoD3jWYse5REJpbhU6QQ_PEcLHqK09dFN1DdAm0suhwUam9wjFZ-zbAX66eg9g-oORTelVdI_nOXW1wHx31M2cdr7PnKxkV4KxJHSkqjjytVX8jbGP4futXsXzS-WnPgow8iiROubmNR9hAiThUlAPCIDuBUzI14FQd26DBSExKRfekvTQNmFGUQ6IdtwsbCpkxGVdgO7KCtPW7oUmUJ0FweoIJCTt8pKLJWzKZjn9FtJEdEAeoU0wwxxlo_YqQo-6kpQ7HuB9SeZAgKWz7KwbiRk8vFYWr91u0MXQBywm0l0-fekTqo07XlTzLVtWFtj-myD0-NfWzSvlt9K9lYU96ODJSVm1Z_zKHxONwEy72PvcSqC0TjNN2e8yzkPixORIvTLXhQRAne0AxSlqcuu5AaDqI_8OXwXbYA3H17c576X4Id1N93WMCvnguvxp5Q80F1UJdpletR_3fPZmoIWtcVOb3bQNIwFtb5ypsmkG8pZ0mq1ANNmPTgsbKrWRSjYgOIrm02JThqGX_QiPyJIX_nx700uZ-8Y1jIXlnaUHschcXlZOmTIHVxHvNJn6TNHJvTu2r9P2TUSqL6TE9Dm-_8EBmtDh3I0svDYCKYSronslOJuDk30NhW1pA2uLd27Xnrv61RXHREE71qlEzOs2RtX_uj1pw2QOpuX1AF05SI18YEFmGoAohsjk4bxeDTh8wavA1AF5EW2NGs8_eNB_91lDK5LJyNtGzS_9P9a6rHYVZhvhvuDr3Xzz3EDYLzjOB7Zj6L57TfpFXn7UgvllK6b-49vW5XkO_aguOpOygSW_QOaRlNWmIaMcXwgt5NIeM5CXRTrLnvUE7WcrJu1677MI5wusCHV6U1_6PNP46sw61-I8BH_wdY99FPfs-iv440WjHPnADlOhZ-zr09sWwVI4vxcJSqPqUfL_g-J8CdTrGl5LWX0Mn3MDgMH13CLgsr9PPJpLRWH5nWc5CxoZwRfAikfcpVXXKdgSD6rsHU3BVjTa2sCeRYhIdE6dJxwfEDboKnBQOeJ7EoN_5CwZtF2l1TqwxHVq6OZBadlapdZgSievurbA9kDwwQ7gOYMCxK5lH8fHQFGu7CU2NkyfFQe6fJCI0IeYzQCnTlm0zD9h2cBP_r11VoXj02rk4QjzIOvyJekpIH6RzKJjQWquXcQKjGKxEupBDM3XAN11pOwBCFO-YL-yNGQKYcrgDdqa2noBGGfE_hYuWCybFtteDk-Tvi8itp3lGi-0yePLgu8hML-Kc_Y8yK6hk9c_hACGC_pJmi_UG0qRH4cN7_BwElu1HAl7LnXSvDNVXBM1LxKXqGTi8Q7xIH2Ax-fC_k8DN5DYpItz7KAkqw3xj_Wqme0xC4qeAwb1cxItjFGu2YBJ5cXfGooWS_tnJNn8byKYoMP9WfaLvZgSX2THrkHKxfQcECCE4vFw9BmSq3QHPiQMJuEUdHRDxt_H-hKw0cLGV-j7G9Aio1QTiQhg_dOOezewtfvNxnHEofPRqmu09dgSEs-OZiyS2-qZHYIX3ajEmW6XHtvwC-RZ3Nc1i5FxCOVoU4gmhXDWNRH7xrUJnR-zWvmJGyFp7I7h0WPa-rNbs50J_-2k6RW0gTgJhFwzE2pwmU1RDK8elghLaEOw-auOuYAdw5TXhAf12jk_ECfvyMtMl98WNpAI1pcDCbGQRNkVx2SPrlviTEUjJysdo&opi=122715837)

These low-level routines must be called by programs that have to deal directly with the **terminfo** database to handle certain terminal capabilities, such as programming function keys. For all other functionality, **curses** routines are more suitable and their use is recommended.

Initially, **setupterm** should be called. Note that **setupterm** is automatically called by **initscr** and **newterm** . This defines the set of terminal-dependent variables [listed in **[terminfo](https://linux.die.net/man/5/terminfo)** (5)]. The **terminfo** variables **lines** and **columns** are initialized by **setupterm** as follows:

: 
  If **use_env(FALSE)** has been called, values for **lines** and **columns** specified in **terminfo** are used.
  
  Otherwise, if the environment variables **LINES** and **COLUMNS** exist, their values are used. If these environment variables do not exist and the program is running in a window, the current window size is used. Otherwise, if the environment variables do not exist, the values for **lines** and **columns** specified in the **terminfo** database are used.

The header files **curses.h** and **term.h** should be included (in this order) to get the definitions for these strings, numbers, and flags. Parameterized strings should be passed through **tparm** to instantiate them. All **terminfo** strings [including the output of **tparm** ] should be printed with **tputs** or **putp** . Call the **reset_shell_mode** to restore the tty modes before exiting [see **curs_kernel** (3X)]. Programs which use cursor addressing should output **enter_ca_mode** upon startup and should output **exit_ca_mode** before exiting. Programs desiring shell escapes should call

**reset_shell_mode** and output **exit_ca_mode** before the shell is called and should output **enter_ca_mode** and call **reset_prog_mode** after returning from the shell.

The **setupterm** routine reads in the **terminfo** database, initializing the **terminfo** structures, but does not set up the output virtualization structures used by **curses** . The terminal type is the character string *term* ; if *term* is null, the environment variable **TERM** is used. All output is to file descriptor **fildes** which is initialized for output. If *errret* is not null, then **setupterm** returns **OK** or **ERR** and stores a status value in the integer pointed to by *errret* . A return value of **OK** combined with status of **1** in *errret* is normal. If **ERR** is returned, examine *errret* :
: 
  **1**
  
  means that the terminal is hardcopy, cannot be used for curses applications.
  
  **0**
  
  means that the terminal could not be found, or that it is a generic type, having too little information for curses applications to run.
  
  **-1**
  
  means that the **terminfo** database could not be found.

If *errret* is null, **setupterm** prints an error message upon finding an error and exits. Thus, the simplest call is:

**setupterm((char *)0, 1, (int *)0);** ,

which uses all the defaults and sends the output to **stdout** .

The **setterm** routine is being replaced by **setupterm** . The call:

**setupterm(** *term* **, 1, (int *)0)**

provides the same functionality as **setterm(** *term* **)** . The **setterm** routine is included here for BSD compatibility, and is not recommended for new programs.

The **set_curterm** routine sets the variable **cur_term** to *nterm* , and makes all of the **terminfo** boolean, numeric, and string variables use the values from *nterm* . It returns the old value of **cur_term** .

The **del_curterm** routine frees the space pointed to by *oterm* and makes it available for further use. If *oterm* is the same as **cur_term** , references to any of the **terminfo** boolean, numeric, and string variables thereafter may refer to invalid memory locations until another **setupterm** has been called.

The **restartterm** routine is similar to **setupterm** and **initscr** , except that it is called after restoring memory to a previous state (for example, when reloading a game saved as a core image dump). It assumes that the windows and the input and output options are the same as when memory was saved, but the terminal type and baud rate may be different. Accordingly, it saves various tty state bits, calls **setupterm** , and then restores the bits.

The **tparm** routine instantiates the string *str* with parameters *pi* . A pointer is returned to the result of *str* with the parameters applied.

The **tputs** routine applies padding information to the string *str* and outputs it. The *str* must be a terminfo string variable or the return value from **tparm** , **tgetstr** , or **tgoto** . *affcnt* is the number of lines affected, or 1 if not applicable. *putc* is a **putchar** -like routine to which the characters are passed, one at a time.

The **putp** routine calls **tputs(** *str* **, 1, putchar)** . Note that the output of **putp** always goes to **stdout** , not to the *fildes* specified in **setupterm** .

The **vidputs** routine displays the string on the terminal in the video attribute mode *attrs* , which is any combination of the attributes listed in **curses** (3X). The characters are passed to the **putchar** -like routine *putc* .

The **vidattr** routine is like the **vidputs** routine, except that it outputs through **putchar** .

The **vid_attr** and **vid_puts** routines correspond to vidattr and vidputs, respectively. They use a set of arguments for representing the video attributes plus color, i.e., one of type attr_t for the attributes and one of short for the color_pair number. The **vid_attr** and **vid_puts** routines are designed to use the attribute constants with the *WA_* prefix. The opts argument is reserved for future use. Currently, applications must provide a null pointer for that argument.

The **mvcur** routine provides low-level cursor motion. It takes effect immediately (rather than at the next refresh).

The **tigetflag** , **tigetnum** and **tigetstr** routines return the value of the capability corresponding to the **terminfo** *capname* passed to them, such as **xenl** .

The **tigetflag** routine returns the value **-1** if *capname* is not a boolean capability, or **0** if it is canceled or absent from the terminal description.

The **tigetnum** routine returns the value **-2** if *capname* is not a numeric capability, or **-1** if it is canceled or absent from the terminal description.

The **tigetstr** routine returns the value **(char *)-1** if *capname* is not a string capability, or **0** if it is canceled or absent from the terminal description.

The *capname* for each capability is given in the table column entitled *capname* code in the capabilities section of **[terminfo](https://linux.die.net/man/5/terminfo)** (5).
: 
  **char *boolnames[]** , ***boolcodes[]** , ***boolfnames[]**
  
  **char *numnames[]** , ***numcodes[]** , ***numfnames[]**
  
  **char *strnames[]** , ***strcodes[]** , ***strfnames[]**

These null-terminated arrays contain the *capnames* , the **termcap** codes, and the full C names, for each of the **terminfo** variables.

## Return Value

Routines that return an integer return **ERR** upon failure and **OK** (SVr4 only specifies "an integer value other than **ERR** ") upon successful completion, unless otherwise noted in the preceding routine descriptions.

Routines that return pointers always return **NULL** on error.

X/Open defines no error conditions. In this implementation

: **del_curterm**
: returns an error if its terminal parameter is null.
: 
  **putp**
  
  calls **tputs** , returning the same error-codes.
: **restartterm**
: returns an error if the associated call to **setupterm** returns an error.
: **setupterm**
: returns an error if it cannot allocate enough memory, or create the initial windows (stdscr, curscr, newscr). Other error conditions are documented above.
: **tputs**
: returns an error if the string parameter is null. It does not detect I/O errors: X/Open states that **tputs** ignores the return value of the output function *putc* .

## Notes

The **setupterm** routine should be used in place of **setterm** . It may be useful when you want to test for terminal capabilities without committing to the allocation of storage involved in **initscr** .

Note that **vidattr** and **vidputs** may be macros.

## Portability

The function **setterm** is not described by X/Open and must be considered non-portable. All other functions are as described by X/Open.

**setupterm** copies the terminal name to the array **ttytype** . This is not part of X/Open Curses, but is assumed by some applications.

In System V Release 4, **set_curterm** has an **int** return type and returns **OK** or **ERR** . We have chosen to implement the X/Open Curses semantics.

In System V Release 4, the third argument of **tputs** has the type **int (*putc)(char)** .

At least one implementation of X/Open Curses (Solaris) returns a value other than OK/ERR from **tputs** . That returns the length of the string, and does no error-checking.

X/Open Curses prototypes **tparm** with a fixed number of parameters, rather than a variable argument list. This implementation uses a variable argument list. Portable applications should provide 9 parameters after the format; zeroes are fine for this purpose.

X/Open notes that after calling **mvcur** , the curses state may not match the actual terminal state, and that an application should touch and refresh the window before resuming normal curses calls. Both ncurses and System V Release 4 curses implement **mvcur** using the SCREEN data allocated in either **initscr** or **newterm** . So though it is documented as a terminfo function, **mvcur** is really a curses function which is not well specified.

X/Open states that the old location must be given for **mvcur** . This implementation allows the caller to use -1's for the old ordinates. In that case, the old location is unknown.

Extended terminal capability names, e.g., as defined by **tic -x** , are not stored in the arrays described in this section.

## See Also

**curses** (3X), **curs_initscr** (3X), **curs_kernel** (3X), **curs_termcap** (3X), **[putc](https://linux.die.net/man/3/putc)** (3), **[terminfo](https://linux.die.net/man/5/terminfo)** (5)