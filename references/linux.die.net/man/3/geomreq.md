---
title: geomreq(3) - Linux man page
source: "https://linux.die.net/man/3/geomreq"
---

# geomreq(3) - Linux man page

## Name

Tk_GeometryRequest, Tk_SetMinimumRequestSize, Tk_SetInternalBorder, Tk_SetInternalBorderEx - specify desired geometry or internal border for a window

## Synopsis

```
#include <tk.h>

Tk_GeometryRequest ( tkwin, reqWidth, reqHeight )

 Tk_SetMinimumRequestSize ( tkwin, minWidth, minHeight )

 Tk_SetInternalBorder ( tkwin, width )

 Tk_SetInternalBorderEx ( tkwin, left, right, top, bottom )
```

## Arguments

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy)[![Draper Average Guard Costs for a 1500 SqFt Home](https://imagesnep.admaster.cc/ML/27afc3a786f5b1c02fbfed594e3abb88__scv1__622x368.webp)### Draper Average Guard Costs for a 1500 SqFt HomeHomeBuddy](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cb346b56181806bc6cb65963378bd937&acid=21238&data=WhQStyQkEoT1fG7n200Zsh44ODKXnX0MZ5eLKXorkKbGG3Bblo5OKzLaCw-8Esv6srY2Cr_66TyIl_6xzynPXLLOy1XH0pYERbqgU5sv295Y8VjSODYb39bCcfuYM6HGPC-gXpfbUebvhVF_UWzDRc22swVJnphNYyKCwWYCn3-eqFri7zKzmaUSc9Sc85jLYFm241YBjIjxy-oTsG49pVaHFEmC4TUpQyjQLwKObsEgHXd9MdLfJDdExmIWCgwM9611UCwiPMyHvCRFvQeWx-0ryNpuDRzHz-fNwTwsfOwN4hm9jRJ3jWHdcg2Ns7BlVSxrIvy4cRsST07OdpvTEn3wKDFxusVFnP-mGtDxERTTH_6wMnbMNpyNVfkpuoCR1I7jFRfgriRDNzQT1otyCzS7wF6U-AUp0RESDJ1Cp0keaZdppwsdviwnyGnxvGaE3oAC1IfVCxcsWeSvnVeCoImMPiALZErA0grJh35c5MRanL7RHluu2HqHW7U47_LYrnve685H63_L_pfL7y3SPIbXBhLpdMOyGEtlTNFti1KeySRxbKQRinwA6jqB73nHE1P7gclt7fkBFuCuvisf0SrxiVD1bdDiKan3Rvtet-RH6rtVF4KCRVr1ZvXviLAwERl9zGX_4wNjDPb1A5IQF-NwHKA4zeRpugdvg2_2XEhAdTX2R32hbS5cy9-_UxX1tMnBgW1N4IXFPdBp8eYddsOBZMMXWzkbPUNrz5MW0_nC8RZq3N0ha_-bABbOISqSWDV1hb9Hwcr0mTGh7-IzAxubFzxqmqZ_6j6uJrLsUXeonFcflg9sw8cs6oUFu5Mb9-xsTdHkEa9ktjxwT3N5oF6KBCe3Zr1sJv8lAPeePqZb9IXwjNL-97aoTYVTCknEfR0pKiGUsULFXOrDyKg_XPFVP7bhedj_qkMqhafWBBwmkT7OdDIYpqsZptY9mWaxk8Duxw_jmI4DXIjo52nzpDK_zBni2sneE3bu4Yo6WwnhTwjot8kZfmSG9kZDY0PIKMfpBZzvdojy7odSUcaH7Uf-slyiF91-REyan8I7tC0me1pAEDufA3Lb_8Ml5zMxflI6mDZXWpwnzquxEEIXELxw-hn8bDIQOOppWZL7533Ae0PZwPnNKxASa5A1QVH9rdlNB7BNzj_PP7kaqWjI8NiUjqHw3tWw8zTMtTmWPHVW6ezQrUknemJJBiiHugsfcDL8fDoVpYRYpEZkeSJ8cSrWz95YQDBzo4uvQKwVsLMcJStETsxOvPBFx3kjJmPkpODyahh0gX0qI1OrMOY8roT7Go3ffSsQ2T3GzYPnTYYZG2fC3DDJfqWjR3DQzdtJRR16JwZcmIiN_lqrOviFctesY6ZrVrtLGox5WIbilc_8u4FZkQmZCVNMwuKKxHWFm5k1D3aQBxEyYkNAGEVT-2RT6Hr0peLCBPsCthwYWjOmsAgO7o5VRUN85Ddq2anoTe-L-nDBiEks8hPYrVh9h4SWe57jvx71cxFN_-nLUmHh05JCuJPbG0wGlDkxByTmSl3p05LJY24fr4dc_cqQDT0vozij-c0ctHLfO_qcZCotYhROZgnQJGW7nf-iSvb4z-dLPxhv1fmFEQlXKqL4mYbPd6GZkhjj7NNdVoN0-C4l1AAoQZe38zd899euPZm6P2xepjnDT6fxvTmgu4JQHxV5m0B2G44ZUBrydZtoXW166XOtCubEn2-PfgejM8VMuo8EngCP67YNHodTlgDxQVjL3Q0OHrqAQjTQkmhbsQrxwdVCOaW503iuIbBst1d3romaJ4SQh7Do8Qdrwyrk4NwpehReYE5XzVZkqMR4Jupv6lm_EMfkvE4aTilITA_RySJmMqux59Du-oW-itCVcjH7hE4E4_KQ8VON9Ajl9yvzJ9N6O3cI2FzU-eN6-Xqfp5OX88YEYydclmFain7W0Ai4lGilJmgOnZ6nx-MztJu_hh0m_1Ea397aMu6vXPTlN2DlpEn8Q-CIfuJcL05pHSpZ5rIYe4o8qZROxEssL9HE9Ssmb6Os5RHqsuus4gFUIDcqXzwbaqIFt9jQIqv2rAnUlQwIxw_GaqIMbgCPn194UPRCvgo6fy9lwNk-Sfqvz9mRXwHVIERaWknru9HUwk8wRvSca0xWHxLT5I8xjyZAJCSDhVoIOBAzcdYHOgBn&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.315672&tid=82&gprice=iKfqV2XmCKuMEmDkeLj5Z6O1LrX1SkUYop8QpArIXOE&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCRV3_PXkCaojFENyO8L0Pn-3LsASltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgT6AU_QlvF1_Uh3WQVmGp3A5Iar9ezCT0dPolGFcVJrYLHPWb3eFVVSjmQvBNC2bVyH1mF6hssnNJ3EUPcOxlLsTCbLgQVH_OhI_P6-FSIlIV1Ks6RZ0MuSh_Rr9HP3omQLPRiFu4RcLNgaJzQarRnaIl_EJvNsYehZZuG_rJiDNOsAmfC1Cfgw_APhZGx3vgVFUqgE3bk_shzPGfd8xHMvyZKZOuHOJE0tnbMuGe_G8QIJmQo-aAfuzXrw8mii-fvmwSOwFC1q57ZLUR2qtJ0xBQQtWzjRspS-Pd3lmRojpwgBjYBfrhBu3QhRAY3KISft8dhm2Dqw2L_wOEWABtCQnIKZkvG05wGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOlilt9zzw7KUA_oLAggBgAwBqg0CVVPqDRMIodzc88OylAMVXAe8AR2f9hJGiA4J0BUBgBcBshcQGAwqCjE4NjI3Nzk2NDJQAaoYFwn2KFyPB8MOQRIKMTg2Mjc3OTY0MhgB%26num%3D1%26sig%3DAOD64_2U2zdJ0OoUKT7UAgQpsnzlv2Ip9A%26client%3Dca-pub-5823754184406795%26adurl%3D)![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=cb346b56181806bc6cb65963378bd937&acid=21238&data=MZ-HlDxt1NE2b3_qm4u04xpUYGN5Glrxp2MSxUJ0DQuKqmP1PpbFfiwjFH4K08ux5piFZCWEN_Dbx3UP8zbC_ns9Qu2eyvXwbJVtEiZUkj6ceie-GDOD_rK4ewHCp2Nr6MhZXYnLJgS1ecTpBE63Jglu05V9Iei92GtUhdY78G0N5SLIfRkI8ZvOhQS1imgv-V0oJqY6LYYvrP424rGy8M_Da9KsU8WowEVVolkD1dMSF5ofVkcYADxexoomyEi0pyltuxj5ijxN41RzShmdfMMayrrd6N-1mhdg8aW578pd7kqXa4ZqSt10l_3SLx24RNIhvN3zt3ek1W4Bp9p1W-vz2AhixF5vDQHysC-8OoQt7YT-oILrfu2xomyBLU_JQkB9sxE81VAAhM3mfg_ek9X6gQTvU0kmJp0QVmePQdTzGRwahULLOy3K6uAlUd46AL6vjOuFpliicy4kRjWAPJso7dHPp8cVpTLwzXFyKdYtWj81w_-Gl8aAAblZA3y7-5bbv72ahWzr0BVH74UUpxVw26WykeYlS7EqyMI-m5yyaFk4r2a6aqj_ri1DiiOVrsKuis4nr3cO109KKadm0Jn63wDRiPir5oysGjdnFW5iBGAIQvyfixy-UrunEG-CTX8HKwPnG2lI9RcwyeU6OYBK9-nhML8J7qBU-rYUjjLWDpWnUrhQKbEFoQlbPUNobyYPe61GSGljZvr5Yzdwy1z401_lr7lhg_FSO_6O9jIxcn_QAiBj1N7FIJkh6B20xsTOjjFWEqf95oT78LAyS8T-nD6zTTDA_hJouBkne50x3TitM50B6xhlvGaI3qkAda3nAZR8WZBPx1M5n-y6ZaBGMBLZDua01X6NCQwANVCJXlHGEIGStKFvsalyVOOH4PUCvYkkC8s4bEMRnJHTfaLzyEy1yxvbgvMKzrlDlTg3t9THluiqFsyWjp7TuqmghtPX3mvTHvB8_OxIBBuHcVc-MQOmCcthh9LA2SvSCKOkD-vIaAeeryuHeToS-KNwtjul8aHpBv8YS8IZNft6B11bdV4Dj9HtAZcvVz6fTBq2mKigd-sueJKp-F60CFWi_dcNTsq6wF_QqOP_RxE0e4o0-Mj-XNkyg_Xzju0_qjhKEtEQSQDi0_0OmH6L2tBbCL1n1h87LkF_01SxyOGPZUB1GBaMNpxmOc46SA6axUQAnFejixdELZ5wwd9X7PPEjqKQQx1VRy2V0rAVHsfAKK9y8k6dKmyIMfi5veSCx7j-GVR8GNrQrKYH4nmNJpusikG2fYaZ7wpCOWns_mnLLWn5b4GeEDR3WwCdnVmo1tAClBQ-6LOkuntA7TN3KqnCqJQrkcPteEsubO6dLtaRF5QxKoqW3DH5dG0NdJMDV6z8LaLnZRUp4a0D3uFTfjVf5uY1fHKyL9IWhzxhNBeK_GSRYdQf37DOlhqApheHem8TajFoIrCNKYvv0nnJzDIj_LVC2nmdMjSrSADEB2b2aoYvb5L8dJx0YZcTqbls1Enj547zJ1HJueWOCE9ewYBd8IUTkV3A40uA_APUSjO6I4XQaOWDEvVt534FL2bQCnsSAHKKMbe8KnGM3EN-HeSRnyj2r5IBo73VVhLrGClBQKcDkCX7uKYBeJ_EXChP4l-OKdgZdWDawXld_ttOfZgJHjWAsz_wWjUsv1rouPLn12iaF-3jnigUFl_Bf_s-2w_BAPZLCc6cSPcefVBTuZetRsw9Bpf68GeK6sr9B1i5G8xUgSs-853Ny2QTUCZAIQ352hui30OyWwYFhjK2xgLEbTvabaPRTEKosD0xyR-qRargqKG6qUTCol3RyioF7a8&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.315672&tid=82&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSKNIDVfUHN9qc3yd0KRQ9rm8Tl040jbQjydOTFDXqMPk21g17L2EYl-gKLnzQB8e5WPsPxfcXJO5DG6Kv2FXD8UKXXJQ)

Tk_Window *tkwin* (in)

Window for which geometry is being requested.

int *reqWidth* (in)

Desired width for *tkwin* , in pixel units.

int *reqHeight* (in)

Desired height for *tkwin* , in pixel units.

int *minWidth* (in)

Desired minimum requested width for *tkwin* , in pixel units.

int *minHeight* (in)

Desired minimum requested height for *tkwin* , in pixel units.

int *width* (in)

Space to leave for internal border for *tkwin* , in pixel units.

int *left* (in)

Space to leave for left side of internal border for *tkwin* , in pixel units.

int *right* (in)

Space to leave for right side of internal border for *tkwin* , in pixel units.

int *top* (in)

Space to leave for top side of internal border for *tkwin* , in pixel units.

int *bottom* (in)

Space to leave for bottom side of internal border for *tkwin* , in pixel units.

_________________________________________________________________

## Description

**Tk_GeometryRequest** is called by widget code to indicate its preference for the dimensions of a particular window. The arguments to **Tk_GeometryRequest** are made available to the geometry manager for the window, which then decides on the actual geometry for the window. Although geometry managers generally try to satisfy requests made to **Tk_GeometryRequest** , there is no guarantee that this will always be possible. Widget code should not assume that a geometry request will be satisfied until it receives a **ConfigureNotify** event indicating that the geometry change has occurred. Widget code should never call procedures like **Tk_ResizeWindow** directly. Instead, it should invoke **Tk_GeometryRequest** and leave the final geometry decisions to the geometry manager.

If *tkwin* is a top-level window, then the geometry information will be passed to the window manager using the standard ICCCM protocol.

**Tk_SetInternalBorder** is called by widget code to indicate that the widget has an internal border. This means that the widget draws a decorative border inside the window instead of using the standard X borders, which are external to the window's area. For example, internal borders are used to draw 3-D effects. *Width* specifies the width of the border in pixels. Geometry managers will use this information to avoid placing any children of *tkwin* overlapping the outermost *width* pixels of *tkwin* 's area.

**Tk_SetInternalBorderEx** works like **Tk_SetInternalBorder** but lets you specify different widths for different sides of the window.

**Tk_SetMinimumRequestSize** is called by widget code to indicate that a geometry manager should request at least this size for the widget. This allows a widget to have some control over its size when a propagating geometry manager is used inside it.

The information specified in calls to **Tk_GeometryRequest** , **Tk_SetMinimumRequestSize** , **Tk_SetInternalBorder** and **Tk_SetInternalBorderEx** can be retrieved using the macros **Tk_ReqWidth** , **Tk_ReqHeight** , **Tk_MinReqWidth** , **Tk_MinReqHeight** , **Tk_MinReqWidth** , **Tk_InternalBorderLeft** , **Tk_InternalBorderRight** , **Tk_InternalBorderTop** and **Tk_InternalBorderBottom** . See the **Tk_WindowId** manual entry for details.

## Keywords

geometry, request