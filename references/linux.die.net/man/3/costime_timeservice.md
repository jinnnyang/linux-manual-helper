---
title: costime_timeservice(3) - Linux man page
source: "https://linux.die.net/man/3/costime_timeservice"
---

# costime_timeservice(3) - Linux man page

## Name

CosTime_TimeService - This module implements the OMG CosTime::TimeService interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTime/include/*.hrl").*

## Exports

universal_time(TimeService) -> Reply

> Types:
> : 
>   TimeService = #objref  
>   Reply = UTO | {'EXCEPTION", #'TimerService_TimeUnavailable'{}}  
>   UTO = #objref

> This operation returns the current time and the Inaccuracy given when starting this application in a UTO. The time base is *15 october 1582 00:00* . Comparing two time objects which use different time base is, by obvious reasons, pointless.

new_universal_time(TimeService, Time, Inaccuracy, Tdf) -> UTO

> Types:
> : 
>   TimeService = UTO = #objref  
>   Time = Inaccuracy = ulonglong()  
>   Tdf = short()

> This operation creates a new UTO object representing the time parameters given. This is the only way to create a UTO with an arbitrary time from its components. This is useful when using the Timer Event Service.

uto_from_utc(TimeService, Utc) -> UTO

> Types:
> : 
>   TimeService = UTO = #objref  
>   Utc = #'TimeBase_UtcT'{time, inacclo, inacchi, tdf}  
>   time = ulonglong()  
>   inacclo = ulong()  
>   inacchi = ushort()  
>   tdf = short()

> This operation is used to create a UTO given a time in the Utc form.

new_interval(TimeService, Lower, Upper) -> TIO

> Types:
> : 
>   TimeService = TIO = #objref  
>   Lower = Upper = ulonglong()

> This operation is used to create a new TIO object, representing the input parameters. If *Lower* is greater than Upper BAD_PARAM is raised.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjFWzbcJa3qI0L-4825gKHsjldcEbim75Ry6OtiuyqaA16ecrenp7dTwDo4-7SovHRE35gAFNNMmnE0VQWm5GmoYSNPWpR_-kEpMlI15abn4GeFfj4nPAcxQBOWVIvs2-Li76SToueXx8Mg6UFw2fEquhmDYosTaEkaT84ZQNF6ROuztTTU8eCxIuHSyQgbIE8kQOOSKjXzG1flS-MIog6mq_bo_JX4csA2loswC10BL0yZePQZLAdt3Vu3XfdnLlWA6g41-DiZw5nkDqS2bD8-vJ3hkKbxwAyY6i07oXHw3BV_x8IHep73CDNeprNqc83LifwsPCi5-PjfwfsQJWYDml4Cw1qUx8Ry8a8dk91OQBW28Hb9XMZ8NQQJmTbxhhX67lCE6mKyptCOFoKbMGoZdOOe22kVkDMs7YsCMiJ6e1uiNeZ9v_6oHYOnsic1ZT8umwYhj1QTxIcke5Assf1cQmrgKE1YMquXk6o_RPzdGFP74QoTBzhJqyRt1OHLxpwC-6D-Odzm5ZAC8O7nJFT1YyUb7ODPrWydF7NcHqaGlHCws7q6Tdy5_fSJTXQkID-gUYQzWsG1D4vl-LwxCcc50ne4U-rnswfFQRZJHQLnSquMFKETphYLKVo5camlGKFcArN5vhjl82TehOx4JRZloZDsH8-alOw_0o5HerFsiiUDwtqFOSdfAsNqvzwqiuy8Gkn0gPCcMknptjeJdQPvGyjx7ewlm5iZQsb9XPQJr2Bv4UyvmF2Mfg7L6Vmg0sbLCQrRVgUDzSup1Hq1CWCecponWkOy-9ZBczgbjC_k1odUayts1eVc8px5EKTdk5T19aLDS12iXjfrtujxfNB7Bcafou5KP2hXuS-ImQVP36dmzE_Gz8SJ_QEDNIMI6193Sk9lqtziOO1SEE-aaVso-YJobJkwRjlLM0P_A923BP9neWJzvy1BFOfKJ3CYL697d-oaKcEnDMzq0CSuOyGrNvmfeWcmrPmkQTtCGJFMG9NGHBeODCRhPdsxvHT0gpvVJ651jlMPwTAY-THiOpozGP4m0nPQIJfoBG8GTaespstYNv6Y22BH02EtKY7k-3MJwqTz4dFkfWYKxjoAwWcYnEfVgRWih4-hZwTpH5QM-UAlwK3uZfvzWU6zULtz0WGfj5IK15yxhbBGLpbmdKvbohmDLaoqthcALJEUr0J7hnVm4KfKCZmz99niBU7jtdX1bXMeNSsUMEMSsPEKT58QLh-jJDcFMzVhj3I8cOIxMmlGBs83DPV9tFreubO7OMPeTn9Th8dbIFYabWRT9mtiECxysX2wjDyh6eQ1FU4kcWqHp3Zfc8QD7iPSoaKQEEo1Tsift4nmq0J6RrQXdMUS4kPaiJRzQUSOesS-kC4V2kD7S2-AMq9_Hr7swZwv3PCdcvQ_UH7B1bU8LPTX2X67UXbjTNguvSEqyowd_NmWSwVwEp7fqvg9e6F2AjI41-TajBv7g6NHRQsRwD-Eo_KI39T1J81AeeWOrVIFMGdGqjhNJEHAdgE57JmSNiqQm_5lDFB9rPYRuu68URAILfQTmxpFF9iwL-Z9J2QKNZ7r-hnkdSF3mEYzlByLVifl0JLy9K8R9q0UyDZ5YtvCKTLlsvSvQGQLAZ_rLs9EKTXBWKWflHa-yi228POX_5co0ex5cXJI_NSy3exVj85vdISIxNU9JBxmKExcSNXCBOtsmZ48pZ9iGXhfF3SKVgoqkNjirZSSrdgcV9LxZjE-tkg3iOsfMkJojOXm2Gu-yfExPTpJKal2YB1zCAN7oYVmclCpOgIrayWHIUW69cmcnYVkref-j4XtwpwbcDXz3zZ3A0YphQMF7ty-pMCap9vTr6O09WzZX8mD3IDaf6Kkq04qAvrz5xMnbfE4LoVDo_xurptvjQaatB_pR6rJE04vTxo9FCL_3bMv_qA1SXftMPTRUlpKiBVkgnMGv-nUCRnCOkg4HTRDVLJANXWTQUsjkjFQV7Xs2QljxbEOz-cQuNAdhMSKroIQrsE7iH4Ysli5SE84_6CR0KthrnD6I8u8EOkbnGDgYD32VjiQVPaafjw2nsytpL4fkGCHpBswLx9P1thpnDsUHb-JbC9GlpeHxUqYyG9remLa2eer8JF2FtaOVuYu0RRRS-s82U9iFXEyMDJ23s72XM-If4CwPas91sAY3vZi485Rn6DGK83KRedYHYcwRt9ae008M1XD-g5ma8B_GJKHJ_js9PcbFZky-1unGiO_CuYRi1MfUjYpW5dPaP9yG1BDzAMEZqX1cZS1JlPfXqrN6nOYOUpcIJXFjrwnJSEdorxwCbO7-fJDB3523CPFMSTc_QseNH9n_KtLAWEMibi2jbffKJZsdmZz5uc_bFB4HNIvvlsuVQC0Q8McE4jhGekbulsqS9JcpS_oHMAAUTqSMbtMmIUw9PkwCAVXWW1ybdQoqnuXrPw-KoQHeKJG8_PzIhuadT1TLSYscrTplp4pDiKFB4qdkrh0yfp3HT87QaQyIUi3IpD0wZEN7dhFfZR2rDJYsfHrIGA7844pbjO3hAwiel7NTTSntlpYQUa_fGTjg&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRYP-mpuilFZYN-Wfx4-0i_OgjbOzxSoX-0CjlfpVL8L1p4QW7PgjmaYM-DM7gyUOT22pKJNaF3SPxGEt80-2XYu3B2yg)