---
title: explain_strtod_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_strtod_or_die"
---

# explain_strtod_or_die(3) - Linux man page

## Name

explain_strtod_or_die - convert string to number and report errors

## Synopsis

#include <libexplain/strtod.h>  
double explain_strtod_or_die(const char *nptr, char **endptr);  
double explain_strtod_on_error(const char *nptr, char **endptr))

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-D2xoqcdxncZafWesCm1ZKlWKxQWG7EuRhcbD5eC1KSdNm1t94NsQ5wUv9UGpSMLvx0997hyBt5hiN4o74n4VOI23oScu37jUrFcAAzxcZMog42RsA)[![Advertisement](https://s0.2mdn.net/simgad/12156120555578796090)](https://ad.doubleclick.net/pcs/click?xai=AKAOjstSx3v-fjxz6f4z_eoZzM2mitArRPtqjXE29typNuMkOQfAvet-u_WucglJoaU82IXX531r55hfs-_eTfZUguy3xDo4wT3MBVe3QPzGawchnuWxJi_2Tck2uf5Wi_qCvhJynjZFFO1UoptD8PBrlOGY5qxZx4lVUHe1CpoYoaxhUaBEgzLjDrj41-ksC61og33UJuizx5POPbCYW9_xdaQDoso_fDV5m5uq2TmW_qpajG3hlvq5pXStep-ygD166BVwcAnw3RMQKaUGg9_GHwE0DGq0U5TZL0AxxoEoQhA4roVamngaKUpAu0UtWe6sMjwPah8fnC_K345vcA72Ptp_z7UD_IL3dNoAvSsZe0iLa-3DYwx9M_5X0oqpSKZ7D6BrS8vp7BlzXWRE2YUmrmNbtws2SaYFt4Hh7rP3TOTjtaNf8LYRqMEuPP3Lz90fzBQlYHF_6oNrxscPerh5velfSVlAz1mokosX_IuLDFHl6OuCq4sZaGnqaPtaw65sE1rzeh2dJ4JTHj7zyYUZedeEReEeZ7T1dAy9oDQmPCU8gPt2uBuqdoWJXFvPiUMzNOYh7EkdcJLBDSJsqmTtA4yyjGykQ59RQqEk-jT-YQRXmCtPdPPzLMhEWm2vp_up0sjeMPZ9x_sMu57s_mYj2p5qVpxHEIKK7l465pMszsBhbT6Mevt8dKWHayZgkHvydTpQGEGt6Zrt_o6Zp3C7uE9WRMWfCtZ0guG-vnsncUTpR60nTVG8a7Ag8mKL5Kj_cy0O7Ier7vFQHxQu_lClDGhNsqn251yTsBGegJYBApYtXrLcJjVv8qEQ7VwZgfez4flPsHAZt-r1wv-Kbd1EyOlho_lF9-zhisl0C4wdWIwbJ3BwlDCHhkGZkOz4lDU33MbBvRf6PpU_VwJaW_G3cfoSyVot16ODrKgjWEp0b5KQvcid1Ampk_AkMl-Wlxt3Cx55fj1aIGO3zcmqKfN94q7U5q8cDigU7jjcgnU-wJb7hqVoJsn2RojWhGnDhCr11TdyYVUC9GL0E8dtiLhbQpVSqvRHpqQfpYcs1BT3726XlZSQdKWKKLM_LTKWPeFyVI6VmGhAxAWm01d78ycWnxUcMvmhHmve0rANsCH7Pap5SgFZase1Z4_zG7UhSwj5tdMEWIIoPW68BknrXjbhuYSh0BMf4vYa_scYBUxZlry47j3bSjY7z13_Jd_jRROem6AiyNOkxaO_UKOvN1ncpWE1x4XtuTX088T0cUjgDWRpapP8LxvQoHRIocJBnjaSdDdQp6cmNKXkWpmw2v4xV-Zi2_klHt3fBDRhUEEx9Em3WgRcRWAjX14uew3CLxD1r4VTftlmOkXpU4pKozy7nAZO825IjKj17u8SrbdiX7rDB_yRUvlGDg1tIJjkQ4khVE2mmpOzzPx7CO_W13s0Ku4Z1p-QinJ_oBHZF3qAh2cvwaefDVrTO6hgy9JyATX2E9TAX78j_w1l6N-fNRJn3BrdswsF0dYYYFML_HMGq6qFGcKE4ygkrQvLhNoxUSdiy_tHkkpTLqI5M0Dli8YdNJQz0CSV6A8jEptXG08eYkm0so6UhheH0wCq0R4cEv-0fvXPW1MQ99ngFizyeD89ydg0yu0p4t7IokYV3cZDjKQDMKx0z3LULAGqsp9b1xk4t0BOthE-zYMHnbuWoeWM8BcLS7GWJEuzIlBmMLlFIgy0IruJ-6v2wQ&sai=AMfl-YQ1ASxLZAIK4ju18su603wWlgCMdLa8fmIuRo71DTdCROPH3c7pAxX9cTapMjeJfofU1X2znv0vVoTxDSZdXmsh4fLwDruQBHViNlWUFVsuI0ZxryYhjd3J15u5Nx4CmjD-JMCxOoivGks9XSCIatSmq5Hn5TNkNGXuFjgaJa6aCNQivmqJunTnuavU8dmzNTOQUspp8K_YIunwXfiCr-GxbMmlLg97TE-DhLnOpcumW0mynbC9Y1JRUHwtbsGq91PSXEJEXtMRDCm_2Jd8IyryJ_iapsBrzoQzSKIKV45eD_2xE-xwMihY92IGrkHnX2CdsFkFy23-TbOHOseNfrPxWrBtCNzuM5kBFZ8Tv9VUp1e2hLtaVDdKyLuzNx1qPfJYyGn6AGmrIG-CfhUB2fTv9KF9H50rMv2tZylumkrojxUwt5ExSWypYhIhYc5K9MpGBHT7s5yC2AolCqgXbTdpdsvYMsTfpUC7RCDOJg-8eW5lMQApRZeu1iw3pWDudMyQRQZwYawVeyKLQYDE1SaIihCeHjEuPYc9TQ-D2f8G1tpu7mPUy6eWuA-e5AXZBHR0p7JkKSJKnLH5GizSAU6msyyZpBkjitFD-UMySuYexSXekNLqZmIlETFzQQSxKz2YAsIshyJEukvijassZHURbGK_Clo9oGU-Ey-b-X4t5ZBhVKCBOq-VCdqfGOEW8yuKSxTcXD6hHYVyoyglGv_buMhR3bTpcc69nooRPBwRf73TlqpZMcT0&sig=Cg0ArKJSzB8HNVo_pEEi&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWxHdpn4b0bEHiFXDycJUpHWQlpTelRdaSYSPbm39UB1ox7aQTkB5uwAEN-yvwtPZzz49gVxgf95UyHNPOZzFE_8mYje0jAOxjs1lBYTOjjoTejrO5rMl_63ePtXZDvorFdWsgRmFjf5PO3eeFTVKQ_X2gCRY6JSUVrVTNi9Ac4YFOu_vA5hyH9F_xCmkEpbIaERwS91_IAe2cXW_XC5P9lk89H96QLlAv7ue3tjxFwWRsh7w2EII9JuajfwWd_T2XVaW3p4s-qgU2V0T78ZojsFxEaDCGoOUyfAFFRi1PrHia49-JCT3hQDsPKMkiUjH-ZxzCNKDe3etQ64T4fVHOUu1oWr0P0qmhVxEPa1acHUNHv8EBJFaI_2McIC6xqxELeU1ZI7wpjs7onsrOmo9_9P5DQnLdYL0hzn74j9E1ZklmdmkPsnZlWMlKY7-TSoGfNhcIJHYvYoTGYOYRxLo3z8Hyk_WPuAR9K4uoLrq5XaDfkOG7DIpCCLZl8JfqsPoZVz2gpK_p5XjTL0arCf5k8frQ3DWjsvSSO6HBMQH2dsfI-zFwwgwXAUedihiQJ1et7JSxxCMojqCC_07xmr6S9-Jmasa7j4B0sZAd7ARb8yDifNOzFf_qTZH4YuN0zk-ySXEMNO__c278nwJXkOcKLrWiHMdcw9lEODT27yY56kF7Shm81JUBVMO3GrcepLVCbnrTMvNOdBRkBQHJ-Ng55qs0xrHipXR_vmMF56nCPeP22LTsEDkD8C9bI4152rop6Pp8ZsxrrTR8AxRu0mWW2rGrIlQI-xLFHNr-JQci25gpnvZsGGjr2Qk5DpbqWj08AoXyCggIn43jNoXJiMFPBUtNKwx2SlRT_LGCEo5dPEmnr5OREdDa51VgYPSNPcrS04TAu44K3vhaKBghmLsnLSWJ_-gAMeb1UFnERKEEalp1ncMHiVCLDyqCb7CTYffXVG2svipuxHmyl7aAVkAYaMAbObUyIqBV-4b-vFtmviKyqKKVsEM77vjxtRIXLPDpbP0EZZWPSpDlKXKE7s2RHj8MEyMqm1Gfvr_MNECqpOLQ4yQw25LebEE7VscPSebuemYCxrKwdd6Zy70t36WrUq7cJD72cTuNaWALDOKnqf_sMICXa31_R-IuPoVWqVQAEee3pdsZkBR7cLdOs-cMAEHQIw20jaZk_x_4He-dEx7B0ODp2FJZNEwuCByMKg3uzWKA9_1atGc79gJqYx4mWAIRZ1Do1xuEE55OwqLxz7TU8jCQJwWwlIpK5rDe52IW9U-n68uUYmvQEFHnHSz9FHHyxFSDswyvYsEsN3NQdOzNW2mhWUSJ-zOt5JmZwZGhRcLFYUrKYNoea5SNSWd33sJzd9a7LvDRQkdUYfm0_hCm9vvOL3r3Hiro2K5n7Uk7hagIuAR_h3X2NJq1nX2T2XNqVRGcDCGdc_-lqoiEvyn8lNgrwPVkkv-wQlPjGo6SEB-VK0FwNK48Ji2H5gmF7jO-lV8a0cXoodZrgIy9QtQ-iX5SUBr_KczIi9kpH_-LjfJN6WeY94un5xf1lHtfJVzM4NhshhLqcEktjGgwLnkcsLPhSgjnpb05h4oY6DfifBo9vj3kSAOg-zZg_DXlrs1GPsH2gIt31vOAHNmfdcFT-pahnZW3c8-fglqbtlZXjdHAfFpHYmyaDvHNkXDmamw0DpkyAqATyl8Ed-7CSHogxPnFLzdqioAGz_hsWBQ8A8ezPQ8Pn8xZgR3kE_sp_FvoROow7OrXt0jfJ0nuWnExm87Ft0WeBL9am4TBW1ORANm9_92yVofYjnR1SguExS8gWjDvRhBDmgPGDb6y65OFOCpE5RM1CN09ToEsbnTUHJ90BGM90vwIn17OylNfkMASRWCBcvgPvuwBmcnFDPS1QK1L8GwThhguCdIuVcyF12YiIidyD5wl8cqKfzuO8K1eDNrxEXjWXMUKjULcH_lFcF7tR96stjOYhiUmrri-T05mHNHCaklDvHauxvIMHe35Aovl5hnx_swDVb49TQGlrGbzdpMAzaFYstkOI2pokMbaKLXHwlcMs0S07jkumvm5-HWMKarU6DhP30MfYWj0ZX2JWWnmajtpVndaQNAzNaE-zTLbmLg2RjNG-ABoi-GZ9fa9HaYGiZ0ng0u8-fV65o5tobDWv0ttCvQBCWWRAt9v1zI_uzuj1kJ7pX9b1awAN0uqzI8ubK5pbVvl4VB7MJNBgUbJJhDqrYXaVrDkPok_X-gkWlQBtZSVxoBKEZjTJWISAsl9cQNdzWBiAWhNYRvY700V-1M6GD83Bfss68Vg0y-DuktCTxymqTzkPFrHHGqa_1-3LlxjMt4j7efNcfyx8fw65Qao)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRCt7C4hzvayxBFWSSfR4OVRO8bX7VHjf1wyKMZJ_GvR6ATvgUrXrtihjCLw37FTPgl2uqflPLy2WkcZL-wpuPOmY5fSQ)

The **explain_strtod_or_die** function is used to call the **[strtod](https://linux.die.net/man/3/strtod)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtod](https://linux.die.net/man/3/explain_strtod)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_strtod_on_error** function is used to call the **[strtod](https://linux.die.net/man/3/strtod)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtod](https://linux.die.net/man/3/explain_strtod)** (3) function, but still returns to the caller.

*nptr*

The nptr, exactly as to be passed to the **[strtod](https://linux.die.net/man/3/strtod)** (3) system call.

*endptr*

The endptr, exactly as to be passed to the **[strtod](https://linux.die.net/man/3/strtod)** (3) system call.

## Return Value

The **explain_strtod_or_die** function only returns on success, see **[strtod](https://linux.die.net/man/3/strtod)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_strtod_on_error** function always returns the value return by the wrapped **[strtod](https://linux.die.net/man/3/strtod)** (3) system call.

## Example

The **explain_strtod_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  double result = explain_strtod_or_die(nptr, endptr);
  ```

## See Also

**[strtod](https://linux.die.net/man/3/strtod)** (3)

: convert ASCII string to floating-point number

**[explain_strtod](https://linux.die.net/man/3/explain_strtod)** (3)
: explain **[strtod](https://linux.die.net/man/3/strtod)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)