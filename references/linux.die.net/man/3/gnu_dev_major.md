---
title: "gnu_dev_major(3): manage device number - Linux man page"
source: "https://linux.die.net/man/3/gnu_dev_major"
---

# gnu_dev_major(3) - Linux man page

## Name

makedev, major, minor - manage a device number

## Synopsis

```
#define _BSD_SOURCE             /* See  feature_test_macros (7) */#include
<sys/types.h>dev_t makedev(int maj, int min);unsigned int major(dev_t dev);unsigned
int minor(dev_t dev);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CXvMfEp09GZwb15IddM_2PMEUjcMktR5XPLZlWkP_hExKuufPjReschwYykpZvRJSq-LSxXPPgkn4pDrrtepz28VDqn7rV7kN1vHv9B9Mrok1dfLM)[![Advertisement](https://s0.2mdn.net/simgad/12156120555578796090)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvGjJobaGQKUtAtn-it1XE19UDJjNVRyTMvsWlgMreFAgaI29Ll80KhnjM7rOg8QUUOA-lb8sCBCOZFDdY9SseVymbjuDw70Opq4rWTEi671XrSnlFmsPY-Z02j_VSTMCM_ZfoRNCzXTC4X5uBrFezLbDAk1es76f8X3Z5BzhcGoi_Sl3zssdaGi5-t6D8rv9VOLjiwCVI_q1WYfYM6bTYurObOJShajzUt30aKxMPqlr-iFTVpimfEuoEYksvMqVrkdGTiakGnl0fXkaKrI0m6orecJuKSrJgAvYrU1UTc6qLBJg5WU_BcoWOQqH5XVdTn06S1Icm0lf7okEWWMK1yzeIFVw1yzQznQGdjr1EaGamfHLBuzJed-2obM63y3g-uC2KUlAdCJYICRESIi98w51643NrpqiZXleNSLD8JRt_Rq5obCPJ__z1E3Jm16kxNGDoTtOjvT9N1VNtDgxqMRU0R-LcPx_4SUVSM1wbpn2QXSpWiHmaY4tl1RN2qNvKQy9OXvgOSooN-2gyJ6o3NBwd4tANcAVGz7Tyjh6bbpgN3b3X_piu59de2eg1slGBHHhHojzw-CObnAT0XzTG5d-YytGJAGTHWhLem6xDlKpwEFKbJ0GIOcm9Hv_mqFQya6q86ttMQ4hul4esExd5ELdtsv5jbnrDEoHdaY3LnU51PwaC3CEQG_ZEuxRjswUNYt7UXikAGixI-EO-rwq2BKO1EDXx18Mpch6zRQzqd4fN2sQb3PXQthbnzU9xS9RzkwzTEZLRWzKgD3XRJBK0L5y5lKJXcttg_KDF_i4_v42sp0Tv2kggBKO09cLoo3YUimJOX-lD1MRXOuPtltLmY0Q-9Sg6Fe05BYqCKPZPmKqNU3dpGnW3uNSdC_kee6QpaWCVdCJwRrG2BpVBhhCngGbE3T4-nF9piuVWfmRh8xCgYcw5rAizyBekGgFJfDHTBbMg_8Xu7TQZDdz8Cx-fkrirussafeZffDu5V8bDbtC0QTOkTgWaRBolB-hA_DCxy33jEvIcj8-bruL0SKxrZ1NSUADBfM50IJqeNMGMUz5Rq7ZuJd2LUa3xRh7FD_Ny9NndNBYCvMdwWtljX6p2W31Dyb8VvvgqkNyIVfz3uZE44G1IMtiul9_lkssX7v985A2N4yje9I8yUmQtg9uBfekOk2FeGTT24iRTplbYlyQxcyj9IHaTFeZpg-dq55vYP3LFhwAxYrT0hNjT2-BiWPjuR4f45GXJl4ngVAe9whJZ70ARMN_jJzEuLerTON1g2VLhiK6nUtrL8rMx5ShvM05N0wnXhX1nPYk661kybOnNcFIDvlU48rzZrIWHdH-VET47gdi2UaVaQAyQi-fbmxspLleEEtmeR1M65DjV6qPuTOy5jFoEM5HaDa1kT8bXh5U7csStQvdNSufD4EDZKrXwi08UYLMSeGinlNXVeNUOJHR6fAYazNu9U6y7lxTrG2CAO_PIr9gEM2YMF45culD_DdcXIOOxOgq9Q5xBRqB1IOiig-Ljxf7UXx9RoRmERt-ibnDIReDqYrbZYxaVG3O0ssxdVupMUxIzU-gIjn27b4S57KacxTJdi_Spf9C8mtSXGXKRJnhYbpw&sai=AMfl-YQT9vxXhZUotSHt-hvNP4FWCdBYbtCpgGVcHP7EG9yOllCmgNyl3BFxzU8IdQSM-3SF566u8MxI57b1tWcKahlTGOctHESqDTKAAItLV8o3ZzU-aP6q6G_MvBgArnHAF_V0WXSsw7VjBb5skzVToqRMz9bB7EE4wPDR1awPIdU4jLf9CJZIlpFGGEs1hc0gEMMOS2efTq0zMy_C6M3fyBZSatZEz1fyMTiP9TKt4FkXcewllyOqxBUFmbTdSnm1dINXrX2zKR4dssEm2rxqEt7UqMSGi67WJKcHDLOry7vQ-dBSFraCsY3hMwjuo_1gQ4CtFSgJZ7MWljLLqexWAmdXlouz8qM5dDaYbeA6KLqb7wHpD2wA32qwuqfLpzoDb8f_rtShzuxS0MytgVKY0O9a4PUZTX22c8CsdlHDt7wqv9E5sk3chGa3srOagitKPRYWKWj6SxU7uucF6R2RGrsKnZXZ5A9dmI8aSRNYQOOl4xPAW3m_5lYyqCMDccm5-5P497zWkcRI_tTTXRZGDuDUDiis3uxQKPDs4kVX7u7n_0gZhv_o0OOs4NUK6AqEWMsYwHyc4Fb7Pzp7gK7QzGAdzE1F23q_I4dc3cQYncymjnd0TI0xpCmwcE-lMRDOKxSSOJTey6AWpOw0KBdDLRT4uv6Y2yhA5bhql_lTgtzxn6e0Un_SlXb4YEp-3SHqaT9YNQ6YCwtAWDY6ktwwOh_dKYvCerAP_tg_D6o8WhsVipYmNTXhngQ2&sig=Cg0ArKJSzPoqrYHeqkma&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUqvF0A_xIL1KxJ3FkWYZJjf-bVUNPEr2cDwKdXYX0X3R7blEih0il9_HzGlwBiKSeBtIqsHffRpWs4QW-y1J2CArmIA5qrHq_9XGl9S8fuq1_CRiLcT5GpUaP05WAQiHqxEQXwGKZWEHn9Y3KaptdizYYt74e9I8lm3yoT4MSiNYLzxJCTbg_xlIcx-Gikj4m4DvWujZ8rd_Kp4864VqkS4scVTV8QinLJkw4hYTVEHTNNctgDe-DMiCBzmJJ8B_GO99gtCabcTSQZhZ7Vb1SwTIl2bBZpVCA_py9z8jPqX6UIzonxXXd4pkK-JgqT-uXOQdHT1WpjDJyaoQBmxgH_0BwerH7AUwhvPsgeqzioinKtgulxjfwQ9KWSwin0fkSQmjRskQTVJ_NH7rrjo4Za69DTdQWlL2IVbfsLhLWoSlemW75cwhZmIxR-cKWxf3rJUSHjlQEdgOiB1er0OBQykH89oeQdMHKp3rAMHu-NQcg-dCzK9YIXLx1EQeZjRcpO5d9AwPwkiypy9JwPywKpTvqbXxTF9ToBDWHVeKL46kHz1h3w246n2JgfEUFrYE_s_i_xQuJwgj7cMu8cNMNZNbLp5q0fpSOWdsts67ibggHiRBBgEPQNhRtMF-KlYkTAu_PX1BCcqlzPq-AYoV3Mq9F9iZK308hECImTncZvb-LUYd_6245Ej2iEkvpHhZDBxpnI75phcsnjaNGa050lqPmir1R_fuinnqoBpKzByHwNOZxDiLuFhrcYtU9mA1erb0sUP16A_nWmpWY3X7PkWRdQzbSM2NItkJTySYmlymotqUtMZFiibUrmHRk4ab4BY-M1s_U91nHdd8MADE6aax7WYDdlQqoaFgTudura0RoPJEbLGT4KYyt3Ikhre7iqTMJ7IOHNaxytC1Sd9ZShe8OD0Vg3uszJiHISCD8zri0FwC6GK_7UlA9VKxsgh011TkBtPT-VERujAC-ZQ8vZ2FrT1Hq5xnQ8S0HSACKBRpvwutWtZ1C7xK2j3Ab6k43Goes4n_g0rdFSs-9P87y_8YBOMmnGWtphmydD7wUHwlEqKxrnIaiUn_STPdjRco_9qmRnNlRV_zrgDrTOQ6OJt5OqxRArEjrW8w5xQHG3AxztOsZfDrvb4zlwjq6SN4XfMLBJStb3NdrJoNYQKtOq77eUSELbqSu5OgrMLHKm5mDRQ2tE-pcZDHBe7f9k6IkyGamaT_oJywzyw52RzhtLz869QJTAeJBIyl_UZBgXbvY2oBgEklnSDzq2FwJjQxga0qruCAkURBBCRfhqZhMQKCwvmb-ZAiBNjXrey4VyKcpmduGPSS0kr5NEMoqGL6miO1E2anX78uqBJvE7iFqTdOBYfqe5o_wqs37RnUJVyJqaCV6kibEY1Wum_hlL_8CiJPCVVXbiVNbLeGL8UbE3KUL43QjFGTQ0d_t_6FyqhfWFejOR4jBUA-bMqC1Z8XW2DkNjT--tjco4QE_jFxyyVTDeiJfuFnMyY4azWy-_raOnVaR8hyfWMlM8UfU5vjSAi3tTHbI8JAp3rmgI4ibTNRQgPwhlAkZhV_ST-2drVb5AY52cxh3rF9Mh8U2NDnDpz4kLBTJ1eakmZouHLguTv6QzBHGws34zx0WP77rRcRs-0hnNICXDMf1udgwnY2ZgsfQgIp7XotRGK_rU26p4bZV84yP96uftZHmOkZyhasy4TXhXwbQfcO7s8wpu8yScm8_QDC8Rhsbf3DYyQnsKP5VKG57GFyf8oMsGqJTGYVToh6TCiZ8o5pIqdBIvxiuSz2HJinhNLXEVYfpDwa6m2HhB8N68LcTae2k3g1VKODi5Di1zi4q7rAwRxc5-eGIGFEyJaC_C2LHUTsj3Kb6hxjktuZpH79bbH2-HQSm1EK-MPlO1LhifnCQn3ZmthOeo6zFnP58HGW8QLKBe6isC-uSjvnFc5StKOX8akV6t9186Od5MSrUR6SS5mLWGn4ybD0Qra6Jxjn9sYRMbWa6njNfAUqbC9R5ZX9V1RMnDAc2Jd4tN7Y-YgBOEveE4_cmCpVndqdJNs6ht80yXnSXJ7xjCsVYruh7kHSqP07FqqcOVjMdW55N-Zj7h18NHIrOc2bLq52HhYNaVZeWgqrVDVVqoWLEirc0gYIjJSR0OLRH28eA262CMB75t-FwHH7Ibc_oZGpZChjNpApoWkuLZKGAzyMDNGtUWUtQsaQ6boSPzEmiGXMJbdhlYeX5KR98VRB5IHZvP3Z80ToyPNeQ) A device ID consists of two parts: a major ID, identifying the class of the device, and a minor ID, identifying a specific instance of a device in that class. A device ID is represented using the type *dev_t* .

Given major and minor device IDs, **makedev** () combines these to produce a device ID, returned as the function result. This device ID can be given to ***[mknod](https://linux.die.net/man/2/mknod)** (2)* , for example.

The **major** () and **minor** () functions perform the converse task: given a device ID, they return, respectively, the major and minor components. These macros can be useful to, for example, decompose the device IDs in the structure returned by ***[stat](https://linux.die.net/man/2/stat)** (2)* .

## Conforming to

The **makedev** (), **major** (), and **minor** () functions are not specified in POSIX.1, but are present on many other systems.

## Notes

These interfaces are defined as macros. Since glibc 2.3.3, they have been aliases for three GNU-specific functions: **gnu_dev_makedev** (), **gnu_dev_major** (), and **gnu_dev_minor** (). The latter names are exported, but the traditional names are more portable.

## See Also

***[mknod](https://linux.die.net/man/2/mknod)** (2)* , ***[stat](https://linux.die.net/man/2/stat)** (2)*