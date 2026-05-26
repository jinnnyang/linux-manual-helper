---
title: "getitimer(3): get/set value of interval timer - Linux man page"
source: "https://linux.die.net/man/3/getitimer"
---

# getitimer(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

getitimer, setitimer - get and set value of interval timer

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Draper Average Guard Costs for a 1500 SqFt Home](https://imagesnep.admaster.cc/ML/1dea8a67f728ce0b3b478714106ded5e__scv1__622x368.webp)### Draper Average Guard Costs for a 1500 SqFt HomeHomeBuddy](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=3e2579d8db7b47dc2381397bd1a633c9&acid=21238&data=oY7q6dwFVm95Rkez_IDFbbQtgrC5-ykJHjbMfex2ytVlrh0NKOL857KdzbX2hRIMNmHcFfy1XN8LGjK35AximLU6o3gLqYpEAcnC59DH36I6rn03zdSyvrYjtl3sCATY3BkVQ4qztIKqrL88IPUi398a9FiDbq-jkkdrnBaNIvv0c_kfVradMqlXK1JtSC6NW_Rb_0BN6o_ofkflhZQlDihVEd0ggqZLWy0q80qFy8gcwT5RjsaAIaiaaxkr5aKyd7BJlwWzhFUotk16KcuLgG5M6aXtY-bzZl5R61AEou1Brj6EhTc3GOOdgH7rpinpKA912EUsrTxbkngGXSmcAWYmaoOQ5Qm8optxatDH7wTRtpUEhMqA-A0YikOneuQMS6Zwpo6SlNGui5-IQ6C4wrcAFdKtn6rdnC1v_FzVc0Ryh_Y-t-X1upS_gKrgm7jt39_rSoJrmOnpVJg-jPpgrLzu3qTxNjFGWaZXxfmDT89RtvLboJi-t6Jvc-h7uSGCDiXXfDuL3Ov05D3I12tRN6KwNaHOleKZn8nbpP6r55EIgsIiLDdKjCqZz53UiPRxt6wECcnh13pvL6idR4hhbpDaQQQO14MkUpniN2a73JUL1VY34M7S17MRK_VTe5zUwnpJXCQXdVYgpPr3GcYw7XSU8bsJedGad7eCaXfkhzOe6U_Ml_eP3N-mbiH-5lEoRFrr0_p_fSTlSsAj1teqDjMnBTi1TJP2C5UxEuTkVrchQIXq85ZTOWpPx-7bzDmQB7gpfVuv9Lb4G5W6L7HdQfzYg_2GaSxDEQwhGPqTyTpwJfUF0ce2JkwTEIXyPg_a8GgFPMI_Zrawl4z0SST50BNyjHKiH1lccDaq-dIzJtcEqUjHZYRDiRvbk2lpjTPoyWPMFa2RumO-JtFtwW1gN83TfkrvUdvk54j7FJn5OQ_C8HJ5RTRjN3IV57SxQuuGU4UNsd2sxopMv7u4bAYeUKsRIBnfQ0a81nsV0ZShbQeIgRYGUJBAbX7LaDznNinI5dFeXw4w3m5oNU7g6nPkbyCcIzXjq29qCD3IJ0uUdQsIRdE2MmwRnOl7GGL5TttDjuXXFVuspPxVF9yZNUnmw6HovnQDFSUgBKo4IusYRTKwJ9AZHnlD5t9sSez7zKD75jB_Go4ivE4FMg_xNEWREIMVj1ARaL_6EUTuA7hy_gbaQMRredTtY_lN-3rWAynG3anmyhDXU5B4EFXNYwGrKKK-w5OTImJ6pD8E4BO9hyAa9hIzrZnt-Ebhb4lgSh1J05CSTecKLo1SLXLAEGyhn5So1HVj1TENbXkqlgLX4DcIYi70BGcsRYT8QK5taoOl47F26CVFOoLOojKx0TOP2BX_5qKvMykoaWhx5V0KA8l1VkdbwdqDhIKQMt9PlE93tf30uTbQoloBzlR-i3GT8onPAwZuA9uOyaFvrjbu1EDxrGbICczbf739BQj8dp5jX4VRB7sJ9XgbD90lU3tyoXQNLXTGEoJjNqmDq5brN96PV5Xh5OK41DssR2eb1pSg_b7ZyIHIq67w280plpKsb46HCMi8UbHTSsoEg0HnTtSrScHhTKHKsNLnQ2PvenjejWFpkcsW4d3OCY345cQd0H3w7aJKjYRaA4h_6SjW2gGOYqYJBv03QWvnG1keN7LIWhizugUKaevW_Elce6CjbPGQPfYScV7WPAyrR20jrOTidOir24YjRQC6bmsiY4IHNlFgBlarkm_dhLtcp_-xZTEnORdZNyueocXwr08LwNcI4wCzfrUgZH4tURgFoG3xxxyGf50Jt1abqlVS3IoSVkjiXPbaznmhbNjUkjuD_WvQTEuF3mNV6giLSKHGMqLIU0L54eCd3pW1uW9LFHTgztAH2YvGX2i_pequCGEerqLh0QQwZTEiHXGYeTUnh0R5YweT58bq-nHZWjVocCy1n8JlTGCU1TA6dDJ1FtVjZcLolvchdjjyinlvYmcy-mycWQDdAFwJ53YV8ANSo8YB9njjFUEvghjppfDpnoOviu7082j3BeewqXxTSh2fR1RgrEIREFKoaI4i58bOou4b5I3q_qOarCJVyo7Tap_Yf1o&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025598&tid=82&gprice=sMcce7MCKLFpSTQONSqIKMwxld-Ujrvlzh3P0lE3gbM&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCSfc7cnwCas3kHLikkPIPy6jpyAiltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTLAU_Q3G6c-TVswdv67khAYnLidmBobQ2D6k3S1Eobj1qg-f_YjjXnIGyVxv8eeVzACwX5hGTRO-I_w2vWzam0AoA7LdTziSlW-v3jC8coBPe6SIJGsFa7O0zLc8Ad_If0AqdJeTle9PmhdGtiCHUqZ_CnC--qSVoJE96PT_pCocw77TlIJLP4Rp7xJHfbfgKyh4F06oDcxtxeiTXaCe10o082-NXHlOYx8JR8dJMqYP24_TpDsnHoE248PgTbsXMI44ku5zSQX8kBIu0sgAbwxK6ah6zt7UOgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOliiwKb7xrKUA_oLAggBgAwBqg0CVVPqDRMI0uum-8aylAMVOBJECB1LVBqJiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwnNzMzMBIjTQBIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_22b15ohMCbJNTn90L_B5JVkxYOYQ%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=3e2579d8db7b47dc2381397bd1a633c9&acid=21238&data=8XGnveWof9QxmAx99yHXYD0wZxSX3u1mwzvCZ92cONcoyfuL1hA5SkeJsOZjEcX7CxdTCftzgEvCVc3GvynT1bS116xlIk-ckRLgIYQq5r4xl22jTc4MQ85qg5iYJCJNaaEV-pVzQlDRs5tKUgaTVPwuWV9WCmkOsU2BaSS6FOlVfUliKVPR_v_AkyCcLo20IpkseBvODgLXnpy3L3e3kT7lL5DCNEL4v6d1rZRs8HaNzQhBSJF--ydBYJlsFM5qqJildHVCuqBVjqiMqSK95m5tydwsbfBrDDJWoQ9LtVA12MfmIDpjtViFcKnBuEuFGmXVElCm0db9_FqTw-S6MaPP8CLRUfdlhk3HPFgY8xWxJK-YLEymJ4AQukp9RfOwoKrtWijROZCBJ8dMU_3XKQAefl9cruQt193lWL1CVjYk7nAEuf3vTrxQCGXdDRvJsH68Aw0WIoJl_cWO4O9en60GPiFxf2BAYIJpY2BpGHG5x-GiKSD090lHUW4jPMZ2ApFJZanG7nhnIVsfREKar5C6pjwP4Ns1Ksj1Ua1gZgFYX5BDLZ8d8zo-CS4GcgW2DBv4i1tWmqgS4YMeTiUUw80630WvruKt20DdLfTEhVoWMWoudY2DelMZTy-vjq9BrKYbLQI2o8J2T8gDnMUIemwhiytRHLIuzwiG8JmhrLCnPkjLewUCLEiUK8EUOHHNcglYJAWJit67vtNPuk2pZGd62ZseGCLVfzdgpFmIKpckKQaxu55tPYSpcBnvL1NEGRPkZ1O9IhC15bkWJj9UG2Zl6Lx9RGAjFVPaSxMNIVYbfIcQsM1HdLmZ9Q7TEozFkSGd0grW-4qbRIH-CG6_djJU-MZEfyF6Wnw7GKWvPqCvYsUPdJOnElk8JMg8Ur8gDQdyP8rZsxligsik3XRZGt_f3hwSqZMEMzT_Le5Cddj8nMZnPYIsZqj8bKZ6MV_RHR89iesrgELxVGl9BPC6V0FdqbVEcZsOTLao5WqrrDyH6zu0u-BtYqN5pQpXcxaJGfV4VclcdEvKD-ECign7TW3B0zrdCS_j8Kyh_V5Q1nRutny_QSuNugZnP2ZqFt5SuFv3q7KzUQkDz9bwtI4TP_9I32m6Z0Hkjah7ak3d0GC1SssbPFwmcMNED9BAnGwH-0uOagbrwYxC96iwVUnDNnvyKQ0rdPbWWtwe4yz6LMrSw0NXblJM8Hl2DHiw3j17w8YmhJCw7oO5uxL_cWcsmF_g8K1OiPgO8TB_03nsROth7L0sA4kCnv-mB7PvIorxX06zCpUudCnkBmgRV-vkFMJtRDSkSqiMfiOA8W7TE09P9PgDTlLixTsSppNitH_5dlQE_p5cjpDvL1rD21XEieFt-Z1OWaL-AI8pnaZn64N09PMdUTzYean-O8Y5S2U0vUZ71_dTwNKqRj41fmOqprk35JsoVsJk7qFyEEDS45M55WaYLpso8cELDGcfhJIttqZ6xzW1mQU8ARnByVKAGJ1SbieC03Iye98_Ey-sWrNDKtsCMbfiVK3F0qLZ-vzbB5iuUg18Hq1yF0VLwg7upkYfHn-ZmAfpuvdBhIpP8bQhbqUlVm3HChC_nWeKJpZ0C3er43SMoOpmssJAFW05MRwa2ngPkMYx9E1GWeLxqyBvTli8Vg25OOzPlCvmxRTQl_NuMmBxVoWUMWoWP7_f0hHV-7mLko0sKLJwGVn5ccD4NzddGtbFSY7OHckjgUBochBBHDb1vzICuT00YwXZoQ&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025598&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTQYuacHSC4aFKsifGHRn3X8iftMv-2Dg_5eiHcz0i21_X15xTat9GURFa-aVD4zN8RiF25FN1Wircc8Z6XTXmekvyVJw)

**#include <[sys/time.h](https://linux.die.net/include/sys/time.h)>  
**

int getitimer(int *which* **, struct itimerval *** *value* **);  
** int setitimer(int *which* **, const struct itimerval *restrict** *value* **,  
** struct itimerval *restrict *ovalue* **);  
**

## Description

The *getitimer* () function shall store the current value of the timer specified by *which* into the structure pointed to by *value* . The *setitimer* () function shall set the timer specified by *which* to the value specified in the structure pointed to by *value* , and if *ovalue* is not a null pointer, store the previous value of the timer in the structure pointed to by *ovalue* .

A timer value is defined by the **itimerval** structure, specified in *<[sys/time.h](https://linux.die.net/include/sys/time.h)>* . If *it_value* is non-zero, it shall indicate the time to the next timer expiration. If *it_interval* is non-zero, it shall specify a value to be used in reloading *it_value* when the timer expires. Setting *it_value* to 0 shall disable a timer, regardless of the value of *it_interval* . Setting *it_interval* to 0 shall disable a timer after its next expiration (assuming *it_value* is non-zero).

Implementations may place limitations on the granularity of timer values. For each interval timer, if the requested timer value requires a finer granularity than the implementation supports, the actual timer value shall be rounded up to the next supported value.

An XSI-conforming implementation provides each process with at least three interval timers, which are indicated by the *which* argument:

ITIMER_REAL
: Decrements in real time. A SIGALRM signal is delivered when this timer expires.

ITIMER_VIRTUAL
: Decrements in process virtual time. It runs only when the process is executing. A SIGVTALRM signal is delivered when it expires.

ITIMER_PROF
: Decrements both in process virtual time and when the system is running on behalf of the process. It is designed to be used by interpreters in statistically profiling the execution of interpreted programs. Each time the ITIMER_PROF timer expires, the SIGPROF signal is delivered.

The interaction between *setitimer* () and any of *alarm* (), *sleep* (), or *usleep* () is unspecified.

## Return Value

Upon successful completion, *getitimer* () or *setitimer* () shall return 0; otherwise, -1 shall be returned and *errno* set to indicate the error.

## Errors

The *setitimer* () function shall fail if:

**EINVAL**
: The *value* argument is not in canonical form. (In canonical form, the number of microseconds is a non-negative integer less than 1000000 and the number of seconds is a non-negative integer.)

The *getitimer* () and *setitimer* () functions may fail if:

**EINVAL**
: The *which* argument is not recognized.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*alarm* (), *sleep* (), *timer_getoverrun* (), *ualarm* (), *usleep* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[signal.h](https://linux.die.net/include/signal.h)>* , *<[sys/time.h](https://linux.die.net/include/sys/time.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) . '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=f14f51fdd5714cad65eb64d29c352441&acid=35131&data=u4iyw6Abk7Iwp56U5CX9voFvNGm_VkAlVoChbpRsYVhZDdbDlW9RZG5fj6La2KnN3rpupgHBzQoyrTCIUXUUpSsYkCUAhBk-8ggaAAbrYvjrmZSwf7_uDgyUpCe6jq1meY4VelBDpjO6xKEUmCk5PyROlJaUnZwhN6BAs_CH0FJN8AK2Doihi7wUp3wsvERQloDkAk5FqXc4GUbCSbIBx7BLNbLf5xItyQebXQAHZnergDHByjfx-TklEXB-0bKHlkMQzUett1qvjykWi-EuHLR3dsHQBI87gAAyeb0sBPHS59LmfSunSbI4IwUhaZluiCEjYbbu93P9_AndqWQWzLB5yf1JeSsi7YOejnkMMvzC7pXo7nSAmU9ONvIMYvGMt9CdTUQ2AAvtyRVv7eGTsAb7Tqj3nGFk1nuRRCldOWNU3GTtGhd3fxAGDbcB4mm9LANr0DCgjKifmSFfsNHZqn1TMFcu3Alu-V_yR4ljCqLQGKMC2jvc43JL9xkyWnffjUpNyiAW9g-JrpceDg-RQbgBJpV6HCnSF4g3Pim8tihJVm8DpEH_CfGpTqI_wLNnB41t7F0axtkR6no9BNQZU6epyiQhO3tWLI87-geSBjME9-WRJT11xZ0A-JsszrcdsZAjTEmKolf610ugVjAnsMCpg9RPLLwCWdgKAifatzzktI9_IPWPqoeHn381KtuOQlLG7B425yT8mrMM_PP6yF-TW-gmSUCi8-P3EOX0UThaQwwVrvtipqL-nKFVHFrxKgJiGzP3fhVuceGc1z90ldMZ7uChDCrFPEoEKDHptc9LzN9yGPGTW662k14PZQLbrERRkZ7dmi2i8H9Pxl8wmvQnvCMFeAZ7YsroRIYSN1ErPXQtZ716P0rZglQUHlwj3GXyhBvfPOmQ0Rzmf9By3DENXNVyLJY3Iyl-pi_YnmXHW_UnDDzSSh436SuDpYxukiYEQTe3ixuwinObsFJftuFFTW7i73OGyoFSRMirXMXQfwX07k9XCe0ecX2GyF1-4QAa_-QDnpukdomStiDf5Jdy8U0dXA_Wt4TxzDYUUXUeebAID3MTgH4KoXPds8KoxxiInhDjThuPGS5ZVb_BOhQ4DhDEDuGV8fvXaTD57lPcxkq1kZy15Wuh2tq2cbg9ZbBERhpOzAjpz3uFBtbglSgnJljnoiOdI5f2Txg9wl3pvvnXoM3-ryn56JNpre3uMcWZuCT3EHPM6UGvZ0HXl_4b39cXkhIWPEtBuHtwMgnSaACsZpNU515y6HcEb9EdSPk6AHc9qVxnGDYYFdNczRSaZP9uyj0CPx74fKIkb9i9vTh34VWZQ40vSkgI8YjxGz6ADMHler1SMkA36nUjVXx64rneFOIT6c1l_QkGvlRXktQSYhgfXbd6h5m6uCsgw8F1gHxaUHVLIVZbRIbZJUGvSKdz4_a6m74rCty2A0pTCpwczF_CsEK4Q9XAdKQmw4ueFE69R4TSYKa1w3_Qzznwb71FIlQWKicZUJGZzvyN73vGbXsDNWtBWKHBuj3ngBRzYJyXJp_srYomhL5mWKydJklg2kPodWg4w6TEWSGiJvQmrlNZnPNjoOvLStKtAbf5uxnxEu6Ii1IEv3a_-lDbhdJYR4KAeCStb9GI-jhblKdNMTsM_EhwU9gsAU2RfxfbvZLztw7j-t_An6pbdCfDFD5-pS-0d8IshW6rnbXKdCFtFjtOHL2VC5aIDo6bV86hF2G8zKPTj2V9F2kiv6egmwAaF6bW6vr1NnAiH5reuh4b1H98A7y_LR0gJkQz9CkmnyeGWzIJKyTlUtJ8L31BnMHqx3qhZnIdX1man9l8-QV6IeT7a9zDG6RTHWYjHOR0E1YZFEWt8otGzgCXa7L6gmZhALoywBZ3Hp9J-gEoT0lntH6u_Jqzt8u422VJHJg29kqpZjSKb-QhYbPhU4I2kzS2qVRQqH2Z7WK3LipQ3vs0PKWJhr9T7n8pisPFKV9Hp2yx9f9miojCXnS3VXz6X7X1sgTyvEWhJ305frjrHwqLx8q0Ez6hNiVGZlsuSW7BBYcTpQlI1_WMcmxoaG-xfZvzNVn8kCdaw8kaiins5DAysUJ5XZnG78qYUWqNXuQaNgwf0Cygx40zalqgDWkHouo4GxoRKADHg1bed1DYYcK4e_1RHYK-z5YCcwUVBNiTuJYm7zgdJnqa4ETTiMxHnEn4qNO9XdwVCVZ6AWF6HaioTYRU0oO_XzP0nG5hoPXWtgZQd23OcksjFtlpog&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.017608&tid=102&gprice=xXyMoV1U_NYKrfQFJaXPr3ugV2JTWvoe8Dn9wXFIGwY&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCWWjfcnwCas-bHqqKvMcPnqSFqQqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgTRAU_Qdriih1ji1WvdfYnpCwOGDF_MgH2gk6L-hp0XkYB-Bs6mYaJhooKRM-NBnP7KLnQA9M0GT22NX7gIJsDgqJeZavtHjh-hcQM6IUXsfWObVzMp3OELFp5rf5i96rY6EukOXMk70gFHzPyUZGeFmXf9MLceX1ZvwzstRbWCxBzQzLny-VNzNfRvn6mziTSgYNtcxuYJSiC_DbAl16og5n1wP8ishw_PV4Yogx73wfi7rWV9rHr79mWZ_AS-WarlbKXJoXVTorDwegEXp65voYaFgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY4YKo-8aylAP6CwIIAYAMAaoNAlVT6g0TCJiiqPvGspQDFSoF7wIdHlIhpYgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJDgIrhwaQykASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_3V2r2pgvSCfCwMcvGPIhm5Hcsswg%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=f14f51fdd5714cad65eb64d29c352441&acid=35131&data=cd3elQGn2WckkLL0OddQ7IqjGLWcSdUCPP664ze2TnE5wTj7CoRjFw0jPJ7m1dgI_hZmZ1E0r3CQ_U0CDwlJEEI8hY5xhjxb5HXm58T86msVBS8P6Mf_Sw4FU6P1qAKz0zY3nuYe9L-Oy3QvkfGFS45MAS80FWzm0ZS6OM1GnfNRzVFJbmNjSeLFWz5ITJ4uWGG5a8zpwHUiGR6mYu_s4nfKSwknxmWqwYKQeGZdT9PZTxraT2fmlK26-qxolhZ52pDZRdLUS-3tFfTbPSlqGMVV1XmNV3FvPotFpnFajO4RMSYChLiBaKRHtr1zhZNRk2rVOis4NLtV8py5ayQdqFBt92ON8vtyP-Tj_KcQab_Oork6NBtokmUObyFS3PuG4Y2xZY2wTZYVWRlWj2oA-g1k5N4shccHXY9GQdddJD4tiZniHeEOuxj7g85ZvrLbvDIN8YoSiNn_DtThhzHams6swlmyzs5ebH7PpEA4n2ZxRunozKTJbd0T92YoeG77clr61dyswgacsU9ARTkpgnqyzqaPkoX1iC1dc8ZVRsKNnQT9Bz77UFz20QF9c-9okswgqGxkUaGxkiyPP-8VSf2as70ZVKczni3QtOvBlTpWbkvaSXDDy2pNafvloRwbN876X7QmOvA6e01TZs6ibrdigU1_dc7KEtyZv4K_Bkfw_sJJ1a56cf5vOlsEwOCGdo1hc4yzHerb7w5JjKVv_r-pKVBNRYuvWKcOKTdFVHLXYWUXJ7r3xvKajIffcDyHixZMf-zlexocZFNKFsN6lNd8N7kWPOlMtBDBa3IU88v6RfUHVNQK9IS_basci7tXxEKbTcgLAW4pNmDesC9gCKDAUHSFcM8l9XLonsV1lQO9imeCW-BUi4xIq56a5Q6NRB1WaWonQ6X_zpu__df7_fIelHnWVrOMywCYD8Z0gWy40MvfJKx83TLRZBMdypJyDZHE9isOltWQPQa_c-UZ25fnCxg3x2rcc0th8xWPCJJqcQmeFeEtWMF6w6NtXIBFVPaQXlSaFCGWj-IlcDUHRnwH-p0lIMOdUXrPIctGj1DC_htyZ34JFnKPUMdwE3mwunSCQndwi7Kfw4QKlm1VFPN_sfHue6-fLKjC1jUEpYBK0WPAwm0AFoHbEMR0G14fdz7NYtDV_4N-qXpyXeiv-N5LBU6TN7zbfVyzIdIHHaqSbuaQo4oEZOpPp9UV5HzCfv1fdJ20Ll0ENaUBaR8tkp4dd9M0iYwlJbPBvKPvvw7LFCKihFSUpniDcLyI_y26sPXR-NPvNDCZtmdJKm358GOZ1eSUCTWFDhFRufCFFyBvdV5vynMZhVMVpZ0WHlGy5yuP1UJm0eSZwJUG0voUNIlau9te0wTN2YFHbghn76M--iCaZ9n1bK56rbVQDnCC0MDoAOiecBoDxI6xY1EqXrFsbTiSdYOGFz1NwwedKWwALvKP9MsCkOjKHyQulcH18X2o300YQLkPiUnVdePLo4d8qZFeAXZt6iDACv_vS-NLw6SSv6mjRyfKUgTtf7V7nOZMREpfo7998-co7tjgzwvhpfI980IDfNXC7jFDqTw4GNjY1Fd0fzxSL2ngU0S7MNyKqfBNvg1Yxo9UCU6ML8u2q7Haubs1v8-QvVQdmjVWNTGlunug2ZhJPkZP7BxaWPMHMEqj-V5C1PqLF_cRZohMcsaeR9gobbqlqPtiXP7x7ON13zeORtXRWdGkqb6e&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.017608&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTfSVRGVOMrcwDyHLquOPdoH7DGc_1GT4Xwjw8iK2_iEXqqGga0B7Er8dpF8g3RSWb0tS4sFelD6cvknz6EJXpvjhLRTA)