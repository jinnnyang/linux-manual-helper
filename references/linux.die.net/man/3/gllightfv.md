---
title: "gllightfv(3): set light source parameters - Linux man page"
source: "https://linux.die.net/man/3/gllightfv"
---

# gllightfv(3) - Linux man page

## Name

**glLightf, glLighti, glLightfv, glLightiv** - set light source parameters

## C Specification

void **glLightf** ( GLenum *light* ,

GLenum *pname* ,

: GLfloat *param* )

void **glLighti** ( GLenum *light* ,
: 
  GLenum *pname* ,
  
  GLint *param* )

## Parameters

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[日本独享5M  
带宽，仅需25元](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJmrhtIQCaojDFMPfs8IP5-SloQ6epKr8hgGYu4eh8xOa3brcjg4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgTiAU_QCUXA-GsoK1iDhLm1t84T0X7RPkNAIGJVygwM6BjBywNip1DOBfSdwiAq4SXkl2JQPMd4YJlibliKfi6dOJoPQ6cSMK3j-N05TVZ1ctdr-GHZ5r-nFd9BSF_b2bseip9JYrdLbDWgHzjBmErG1gfpjW2dm0eZoX0az7uUZmRxdu_c23omfMPeyK2ZKGTfn0HPn0Jf8Ols3IU5YK7QvKloNc_1VUOw-njDjT_LAd-dT7jfefzDPLTzBoDa-GzC-g6QBnTnh9ik4XyCrZNRRYFJE3gtNkXq7X5YAl7Je4rzvw_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK_UoevOspQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCJryouvOspQDFcPvTAIdZ3Ip5PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACwmPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE&num=1&cid=CAQS0gEABaugfQZv6nhjylxIndXVg6C7pTB93Y207NoBJC-yo6Kak0ALdy5FPa8st0mgcqXX4AtOTtxldR6zha418HVttqTZUnnOUxFI1-eRfvM2hXbomtvhAQRGTyGA_njAjeoM6Aeb21or5SpdIsRk9L58xTCpxAGgzdcqR1SsyqNI-Kz0gFcepbl82SQkIdvMPb7UyjKVUXF83RnEdg97X8Ag5NsC8xMqTT0hFN0PzaOiOtJL5i1N0BpqRhPRknxue8hgpxWuml5sq3Edox1HXQt3LeAYAQ&sig=AOD64_06CAHcTFx6bnHfovn5zLKCMrq0_A&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE)[香港云服务器，仅需19元起，同时还  
有国内，日本多地可选，丰富您的  
业务，拓展您的渠道。](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJmrhtIQCaojDFMPfs8IP5-SloQ6epKr8hgGYu4eh8xOa3brcjg4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgTiAU_QCUXA-GsoK1iDhLm1t84T0X7RPkNAIGJVygwM6BjBywNip1DOBfSdwiAq4SXkl2JQPMd4YJlibliKfi6dOJoPQ6cSMK3j-N05TVZ1ctdr-GHZ5r-nFd9BSF_b2bseip9JYrdLbDWgHzjBmErG1gfpjW2dm0eZoX0az7uUZmRxdu_c23omfMPeyK2ZKGTfn0HPn0Jf8Ols3IU5YK7QvKloNc_1VUOw-njDjT_LAd-dT7jfefzDPLTzBoDa-GzC-g6QBnTnh9ik4XyCrZNRRYFJE3gtNkXq7X5YAl7Je4rzvw_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK_UoevOspQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCJryouvOspQDFcPvTAIdZ3Ip5PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACwmPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE&num=1&cid=CAQS0gEABaugfQZv6nhjylxIndXVg6C7pTB93Y207NoBJC-yo6Kak0ALdy5FPa8st0mgcqXX4AtOTtxldR6zha418HVttqTZUnnOUxFI1-eRfvM2hXbomtvhAQRGTyGA_njAjeoM6Aeb21or5SpdIsRk9L58xTCpxAGgzdcqR1SsyqNI-Kz0gFcepbl82SQkIdvMPb7UyjKVUXF83RnEdg97X8Ag5NsC8xMqTT0hFN0PzaOiOtJL5i1N0BpqRhPRknxue8hgpxWuml5sq3Edox1HXQt3LeAYAQ&sig=AOD64_06CAHcTFx6bnHfovn5zLKCMrq0_A&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJmrhtIQCaojDFMPfs8IP5-SloQ6epKr8hgGYu4eh8xOa3brcjg4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgTiAU_QCUXA-GsoK1iDhLm1t84T0X7RPkNAIGJVygwM6BjBywNip1DOBfSdwiAq4SXkl2JQPMd4YJlibliKfi6dOJoPQ6cSMK3j-N05TVZ1ctdr-GHZ5r-nFd9BSF_b2bseip9JYrdLbDWgHzjBmErG1gfpjW2dm0eZoX0az7uUZmRxdu_c23omfMPeyK2ZKGTfn0HPn0Jf8Ols3IU5YK7QvKloNc_1VUOw-njDjT_LAd-dT7jfefzDPLTzBoDa-GzC-g6QBnTnh9ik4XyCrZNRRYFJE3gtNkXq7X5YAl7Je4rzvw_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK_UoevOspQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCJryouvOspQDFcPvTAIdZ3Ip5PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACwmPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE&num=1&cid=CAQS0gEABaugfQZv6nhjylxIndXVg6C7pTB93Y207NoBJC-yo6Kak0ALdy5FPa8st0mgcqXX4AtOTtxldR6zha418HVttqTZUnnOUxFI1-eRfvM2hXbomtvhAQRGTyGA_njAjeoM6Aeb21or5SpdIsRk9L58xTCpxAGgzdcqR1SsyqNI-Kz0gFcepbl82SQkIdvMPb7UyjKVUXF83RnEdg97X8Ag5NsC8xMqTT0hFN0PzaOiOtJL5i1N0BpqRhPRknxue8hgpxWuml5sq3Edox1HXQt3LeAYAQ&sig=AOD64_06CAHcTFx6bnHfovn5zLKCMrq0_A&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE)[奇异互动](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CJmrhtIQCaojDFMPfs8IP5-SloQ6epKr8hgGYu4eh8xOa3brcjg4QASCHifUBYJ0BoAHjp8fSA8gBAakCNHg8-Om_gz6oAwHIA8sEqgTiAU_QCUXA-GsoK1iDhLm1t84T0X7RPkNAIGJVygwM6BjBywNip1DOBfSdwiAq4SXkl2JQPMd4YJlibliKfi6dOJoPQ6cSMK3j-N05TVZ1ctdr-GHZ5r-nFd9BSF_b2bseip9JYrdLbDWgHzjBmErG1gfpjW2dm0eZoX0az7uUZmRxdu_c23omfMPeyK2ZKGTfn0HPn0Jf8Ols3IU5YK7QvKloNc_1VUOw-njDjT_LAd-dT7jfefzDPLTzBoDa-GzC-g6QBnTnh9ik4XyCrZNRRYFJE3gtNkXq7X5YAl7Je4rzvw_ABJqYqKSlBYgFzcSXoVSAB4XYuC2oB6fMsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WK_UoevOspQDsQn-Q_BquDTaDIAKAZgLAcgLAaoNAkNOyA0B6g0TCJryouvOspQDFcPvTAIdZ3Ip5PANAogOCdgTDogUC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACwmPBAEgoxODYyNzc5NjQyGAGyGAkSAvBZGAEiAQDQGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE&num=1&cid=CAQS0gEABaugfQZv6nhjylxIndXVg6C7pTB93Y207NoBJC-yo6Kak0ALdy5FPa8st0mgcqXX4AtOTtxldR6zha418HVttqTZUnnOUxFI1-eRfvM2hXbomtvhAQRGTyGA_njAjeoM6Aeb21or5SpdIsRk9L58xTCpxAGgzdcqR1SsyqNI-Kz0gFcepbl82SQkIdvMPb7UyjKVUXF83RnEdg97X8Ag5NsC8xMqTT0hFN0PzaOiOtJL5i1N0BpqRhPRknxue8hgpxWuml5sq3Edox1HXQt3LeAYAQ&sig=AOD64_06CAHcTFx6bnHfovn5zLKCMrq0_A&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIiO2i686ylAMVw-9MAh1ncinkEAEYASAAEgKlAPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXShC7Jx4qPyrYHIrgT8Wgb83124ZVr0b0JuW2boRVHlUUKbz-QskHrJrC1v3UkEUU083Ac9eGwSMnBg3VnI5f1Sxi397qWHEHbX9vPDHyL_nzli5zyTH5s2cCkLVK98AkSbS_OC7V0X9p5vg5bZbhTNHNxymOf9slB-9WOT29rXsxfLF4CK5uLMIEDiV103mSoQaFtExxA3jdkZdvCQoEryIzilAf_Byh_1YYUAf8ov3bb5XsljyCVy0p9rb8WHUUD7Vi2ZMC20lkwU4dM7cvS8CfBhzkg-ZD0uHikwPu5rTrfATkcDZtLCcOBhZq-KwR4DXFsUX450LQbG5JYRYK9xmjg6D07iWoBwK307kB6yFWTXQEizCWWdUMjYTaMJ_zg52bsQNC_dux09ToCVUFRHWNOGfOTKs351Nnt4xWbUHFo4jVn_MicFSbe--oRS5O98IQiy0SA16idrOcIsuqAJxEZXYTevCWf15-xZ3y--BDzA2Dt8zTTOW8bWygSwF54WMlLJ6_S2jLcePQkzj_ffS2l7XigfXVZyuTbrDpaX1LZispQmOoeTYBAwCm9buBpGh28W8suDj-QKAq877zgXxPBXpMB6CObh80RJfnvM9G1cb9tA1SLBZTVdHtYbR2ExtKIDL0jVY0yDnMaZVyOApR0fQahpKrsOYD1q3PnZdjy_SRMT0iZ0_9-1JZzV4Ae9uir1Fqmd0Hum4pdXGSa-nQn9FkJCWyeDa8R1BPHXLWvfjw_bJwS1OjZnHE3gvi7XlB5NeTCj06jOvFKYJj7SLpC18C3YveJruCPfT1M91fnNksOnh9mOObi1P3HwrG0tKJncEjM7hK2oqSyjNgGuVs11sFVB0upwzO0WTQGie5Qy3DnP8T8NZsQ5YlUnHOybaFy69AeVa3fQgYsG5q6CpizKc6dhlQvet6ejMBkE7sICPXsmAqK94Lk5T3V26qGp0jbFw9v14Rjn48cklaX0Pq3t_nqnz_oCjg5dpx0P4vCf5T89NhhTZkywoI-rTfkjF81cF8hEhdsDIoJS47GeCM9C_Uroj02RgrtgOu8St3ccTnnK7jgOPAyv9VfYwMKOdDmh6l8jdREevwutd2pf5EY-wr-R_juTqNcRKsUn0jzmX0zwSxkQpfshw1HeIZHzUx4llh0lkHISawiyY_fnHZEO1vzWsyzd_7PIm2NMG9ZlYGBVYiaeuuBzKssjUCV1ZaBvgXOy0aFF0tPjsWSVK1BFcDLrcB_JTQph8Y4S_D9olVKjJwlzb8sphcFPA9zb2nKWok4ENgW1ja2SOtt94quKV6xdk0UVMtl_wtq3AVWTBrq6WZhEJJwZBu_tG-JKdSqcOGZzc6F9_WBcYev4XC9fQeN1gi3Psc9K3L3oe6ZnXK-ylbz5mrad9wmU17UnV3-uzyH_LnLnKeQYKpeu-tNoSWmOGF6xAhWZJ96iLQRU4yaQSeg4VpOD-oo0CRkXmOQNJXPWmabhcR-j6BZeO9-YLTDOEgoPNtAYNe3KAqkehYQASoW59KJUgsB2i3R1icF9f8Qc8inakmAW8UAVRl-4Gx7RDWLtntXNTX8JXOet0NFcSlOed059pthdp_RCWqI3kTqgGyUmKnkZmne5JwIGDJ8cDWLqTmPhec9kDsbWcKnD3f3hr84zMyX38NGkf2oBnmWmIi_SAi_dsvflksT5T-k5VYiFN-m0X_3pkzziybpIR2NslRZRla5QVZWcG690-ZYjgYfwPs2DkAPdNtLHz9ifRoA2WEeU7nzBj02pisCOo5Z2nvi85opvZz7TzqwGsQAGjoW_QXKv1irRD7aTif6s67MHHxgvqDMhdsPteLgn4r59ZahXkr58M5Qlzdmmf8w2d8Zx5pSU4ggIWPqPkYf5W9eFN4-3p963tfl_sHsQxq1nozRAZBm8URbP06U-BpgbvqHpn9tquTtoHvceyBzMjWmidIdszE2ewQ4kwgRqKkapHBLuKIU0_P1TE0suQXCZ4t_Ux-bYKTwH2jT1fkY-gDZk7eC8bdol4KqbirmVbHyNg2CY30DzcKQ8Sq--P1rT4Z0id5m8ePUSzlFbirtvYY7PtQt9OXMTnpUN75e2ml-WIG87oFa0GsIlQs089vNPvWv5HVsu3OlNYorbzFl7-kMcLcHW-Ua-RRBzsFmNZuHkR1LgBgmoK3xaY_0L8HVrMlu1527t3VrOLYwkVG9mlCgRGvFwf7VZt5KaWiJamhC3dVVZ3jzEkoLQYtv899hKN2x2EF4nHG0NIUMezwS2rSKDQ41jQvbGjFRDSd3Q4hcB7VMF7lWtj7bgd954uYjHc13XAvg9fluDzpTzl5MFNgxPTASiACUIkUxwuyZrETEWyju4B7-B1_jBP_H46WThuOFZYnEXl-vPnAaY-f2OC4BzDz9IDYPGpLgYZTGO6E&opi=122715837)

*light*

Specifies a light. The number of lights depends on the implementation, but at least eight lights are supported. They are identified by symbolic names of the form **GL_LIGHT** $i$ where 0 ≤ $ i $ < **GL_MAX_LIGHTS** .

*pname*

Specifies a single-valued light source parameter for *light* . **GL_SPOT_EXPONENT** , **GL_SPOT_CUTOFF** , **GL_CONSTANT_ATTENUATION** , **GL_LINEAR_ATTENUATION** , and **GL_QUADRATIC_ATTENUATION** are accepted.

*param*

Specifies the value that parameter *pname* of light source *light* will be set to.

## C Specification

void **glLightfv** ( GLenum *light* ,

GLenum *pname* ,

: const GLfloat **params* )

void **glLightiv** ( GLenum *light* ,
: 
  GLenum *pname* ,
  
  const GLint **params* )

## Parameters

*light*

Specifies a light. The number of lights depends on the implementation, but at least eight lights are supported. They are identified by symbolic names of the form **GL_LIGHT** $i$ where 0 ≤ $ i $ < **GL_MAX_LIGHTS** .

*pname*

Specifies a light source parameter for *light* . **GL_AMBIENT** , **GL_DIFFUSE** , **GL_SPECULAR** , **GL_POSITION** , **GL_SPOT_CUTOFF** , **GL_SPOT_DIRECTION** , **GL_SPOT_EXPONENT** , **GL_CONSTANT_ATTENUATION** , **GL_LINEAR_ATTENUATION** , and **GL_QUADRATIC_ATTENUATION** are accepted.

*params*

Specifies a pointer to the value or values that parameter *pname* of light source *light* will be set to.

## Description

**glLight** sets the values of individual light source parameters. *light* names the light and is a symbolic name of the form **GL_LIGHT** $i$, where 0 ≤ i < **GL_MAX_LIGHTS** . *pname* specifies one of ten light source parameters, again by symbolic name. *params* is either a single value or a pointer to an array that contains the new values.

To enable and disable lighting calculation, call **glEnable** and **glDisable** with argument **GL_LIGHTING** . Lighting is initially disabled. When it is enabled, light sources that are enabled contribute to the lighting calculation. Light source $i$ is enabled and disabled using **glEnable** and **glDisable** with argument **GL_LIGHT** $i$.

The ten light parameters are as follows:

**GL_AMBIENT**

*params* contains four integer or floating-point values that specify the ambient RGBA intensity of the light. Integer values are mapped linearly such that the most positive representable value maps to 1.0, and the most negative representable value maps to -1.0. Floating-point values are mapped directly. Neither integer nor floating-point values are clamped. The initial ambient light intensity is (0, 0, 0, 1).

**GL_DIFFUSE**

*params* contains four integer or floating-point values that specify the diffuse RGBA intensity of the light. Integer values are mapped linearly such that the most positive representable value maps to 1.0, and the most negative representable value maps to -1.0. Floating-point values are mapped directly. Neither integer nor floating-point values are clamped. The initial value for **GL_LIGHT0** is (1, 1, 1, 1); for other lights, the initial value is (0, 0, 0, 0).

**GL_SPECULAR**

*params* contains four integer or floating-point values that specify the specular RGBA intensity of the light. Integer values are mapped linearly such that the most positive representable value maps to 1.0, and the most negative representable value maps to -1.0. Floating-point values are mapped directly. Neither integer nor floating-point values are clamped. The initial value for **GL_LIGHT0** is (1, 1, 1, 1); for other lights, the initial value is (0, 0, 0, 0).

**GL_POSITION**

*params* contains four integer or floating-point values that specify the position of the light in homogeneous object coordinates. Both integer and floating-point values are mapped directly. Neither integer nor floating-point values are clamped.

The position is transformed by the modelview matrix when **glLight** is called (just as if it were a point), and it is stored in eye coordinates. If the $w$ component of the position is 0, the light is treated as a directional source. Diffuse and specular lighting calculations take the light's direction, but not its actual position, into account, and attenuation is disabled. Otherwise, diffuse and specular lighting calculations are based on the actual location of the light in eye coordinates, and attenuation is enabled. The initial position is (0, 0, 1, 0); thus, the initial light source is directional, parallel to, and in the direction of the $-z$ axis.

**GL_SPOT_DIRECTION**

*params* contains three integer or floating-point values that specify the direction of the light in homogeneous object coordinates. Both integer and floating-point values are mapped directly. Neither integer nor floating-point values are clamped.

The spot direction is transformed by the inverse of the modelview matrix when **glLight** is called (just as if it were a normal), and it is stored in eye coordinates. It is significant only when **GL_SPOT_CUTOFF** is not 180, which it is initially. The initial direction is (0, 0, -1).

**GL_SPOT_EXPONENT**

*params* is a single integer or floating-point value that specifies the intensity distribution of the light. Integer and floating-point values are mapped directly. Only values in the range [0,128] are accepted.

Effective light intensity is attenuated by the cosine of the angle between the direction of the light and the direction from the light to the vertex being lighted, raised to the power of the spot exponent. Thus, higher spot exponents result in a more focused light source, regardless of the spot cutoff angle (see **GL_SPOT_CUTOFF** , next paragraph). The initial spot exponent is 0, resulting in uniform light distribution.

**GL_SPOT_CUTOFF**

*params* is a single integer or floating-point value that specifies the maximum spread angle of a light source. Integer and floating-point values are mapped directly. Only values in the range [0,90] and the special value 180 are accepted. If the angle between the direction of the light and the direction from the light to the vertex being lighted is greater than the spot cutoff angle, the light is completely masked. Otherwise, its intensity is controlled by the spot exponent and the attenuation factors. The initial spot cutoff is 180, resulting in uniform light distribution.
**GL_CONSTANT_ATTENUATION**
**GL_LINEAR_ATTENUATION**
**GL_QUADRATIC_ATTENUATION**

*params* is a single integer or floating-point value that specifies one of the three light attenuation factors. Integer and floating-point values are mapped directly. Only nonnegative values are accepted. If the light is positional, rather than directional, its intensity is attenuated by the reciprocal of the sum of the constant factor, the linear factor times the distance between the light and the vertex being lighted, and the quadratic factor times the square of the same distance. The initial attenuation factors are (1, 0, 0), resulting in no attenuation.

## Notes

It is always the case that **GL_LIGHT** $i$ = **GL_LIGHT0** + $i$.

## Errors

**GL_INVALID_ENUM** is generated if either *light* or *pname* is not an accepted value.

**GL_INVALID_VALUE** is generated if a spot exponent value is specified outside the range [0,128], or if spot cutoff is specified outside the range [0,90] (except for the special value 180), or if a negative attenuation factor is specified.

**GL_INVALID_OPERATION** is generated if **glLight** is executed between the execution of **glBegin** and the corresponding execution of **glEnd** .

## Associated Gets

**glGetLight  
glIsEnabled** with argument **GL_LIGHTING**

## See Also

****glColorMaterial** (3G)** , ****glLightModel** (3G)** , ****glMaterial** (3G)**