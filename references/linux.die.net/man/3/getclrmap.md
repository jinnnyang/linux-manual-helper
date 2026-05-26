---
title: "getclrmap(3): allocate/free colormaps - Linux man page"
source: "https://linux.die.net/man/3/getclrmap"
---

# getclrmap(3) - Linux man page

## Name

Tk_GetColormap, Tk_FreeColormap - allocate and free colormaps

## Synopsis

```
#include <tk.h>

 Colormap
 Tk_GetColormap(  interp, tkwin, string  )

Tk_FreeColormap(  display, colormap  )
```

## Arguments

Tcl_Interp **interp* (in)

Interpreter to use for error reporting.

Tk_Window *tkwin* (in)

Token for window in which colormap will be used.

CONST char **string* (in)

Selects a colormap: either **new** or the name of a window with the same screen and visual as *tkwin* .

Display **display* (in)

Display for which *colormap* was allocated.

Colormap *colormap* (in)

Colormap to free; must have been returned by a previous call to **Tk_GetColormap** or **Tk_GetVisual** .

_________________________________________________________________

## Description

These procedures are used to manage colormaps. **Tk_GetColormap** returns a colormap suitable for use in *tkwin* . If its *string* argument is **new** then a new colormap is created; otherwise *string* must be the name of another window with the same screen and visual as *tkwin* , and the colormap from that window is returned. If *string* doesn't make sense, or if it refers to a window on a different screen from *tkwin* or with a different visual than *tkwin* , then **Tk_GetColormap** returns **None** and leaves an error message in *interp->result* .

**Tk_FreeColormap** should be called when a colormap returned by **Tk_GetColormap** is no longer needed. Tk maintains a reference count for each colormap returned by **Tk_GetColormap** , so there should eventually be one call to **Tk_FreeColormap** for each call to **Tk_GetColormap** . When a colormap's reference count becomes zero, Tk releases the X colormap.

**Tk_GetVisual** and **Tk_GetColormap** work together, in that a new colormap created by **Tk_GetVisual** may later be returned by **Tk_GetColormap** . The reference counting mechanism for colormaps includes both procedures, so callers of **Tk_GetVisual** must also call **Tk_FreeColormap** to release the colormap. If **Tk_GetColormap** is called with a *string* value of **new** then the resulting colormap will never be returned by **Tk_GetVisual** ; however, it can be used in other windows by calling **Tk_GetColormap** with the original window's name as *string* .

## Keywords

colormap

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b89a9f60f0eff5a12a869099444d9119&acid=35131&data=gGxk-6EjZ4Vd5NgWP5p6eKs6G6yAvedZ-mn37fbXtaAKKb903auUH5JGi2KiIfXVO7P4bxTvTwN_fhym7rupUx4zFZkOeZ8OaMtUhRvaQgH_Cw-ZgzNqwtXiOUp04WkrONFKIp3ccy2ckZzoB7ql_-TfCXRh43vn9PgQDZhYYWLddOWzfe3RnPl_1eTZFaVQRrDe6iOMTEy0E4Z6pbrMSH6cRf5nCW1VHPANjy5uxoM3_O34cR9Njl37n3QL942-1KS0vpYonh10GKRMS7T7OpUKTdUzXZMweORHp8M2ZVYBeTtt2Uv91Zj-2il2_TZlpnHsGpGuyKonLF-Udisk8Ye97LtJQGIKsXKn8NyHco82MmaCa0J2pPv-HQSOhpNVh3ZvJRgshCx3PklnSa-W4wDd6f4n0PY93aAfa82ZWKmALrcLvoVvp20i2JQ8nNIQ18X4lzXq8S9DBru0d7Sbl0hGkXEfKyjxNLAXDpEflK_-Khj8TVjPwTdEBuOc19StYLDOz12cy_bCu3tCQWf4nBTeoMe1HFFyEy-GQyxGBTsqSRJwoustaFaERzJs9lhpQwM0jY2BXXCdLORzwOqznBgNPX7itKiDsemq2ffofZWyx8RstH0TWH518aLBTUyKoKU4N-Z2fHXJoEVAM-zK54oeu2EmOWgcgp0aPB_lfZukqAvS2lbhon5hHN8TblV7LKwjPjzU0dlcqp6oTSlfBrnPybu1AC7VKJLs8eOwIbNnr5HsQTgyGFEbL_Zw82wG8cpTsgNfci8jDevxYfR3W_6_L_ipbKifuGdmhH191iwr92Jia031XdJGFH4vikMOwITcw00RXhZZcvcNy9uTLEOHPkEjbF32DSPUOOGDR7YyZ_WBRjIJJqX_sR7z_eGceKcbDwVeZogjZ0Cnt2AWWZ3yZpZxSq7qpPx4mTWQGASu5X4IPhYzXWLD5vRskPnrjVTe7-jGsmOSFmA7ScUmeTtknnT8v93Cf1LeKZm8ffAu00t8gluypH9a_92WcZkD5pbUE454bpJ0puMEQO7gYFyqMYNW1EhNGJRu63YrZzhwbCw8En6teYkL54LoHZCcLH7p2GuUfk85EWECVBuLiLRu5uszCLdIaSQ1CJvUT_lXEuJFh-s9MvrhglrYBNn9PHpblXuPbZ8J-UphFmJUOh4k2yvm91vEU5ZGAe4iY6rRR8DVvBdu5G5_-7APnT6rWt3zZwFszRh0mL5zPK5XBFlQVLTki6DibzTE78aUW-VSl9YvsIG33AHTClFs98aoPhTWlZyTifqh5FxlbLNCMZ80wtLcANVZmK4tFZADUJV4v7b13Pmr1Q7SVQJeC6587Inmn56KUe10yUwBNnudmNS2wFvkBbcQsq-yRehNnv3tgrrOvcjSie5N2T_aFirr2OZP63Y-cRZJfNXVuJIhXvSCJ_0TZkj63vtvNmeKFX5CIDtmXwW0yHxrZjTRe4Nx_8iFi7kpiUPCNdiGCmZ3ghEGY25PXKmWKhTkcAy9_n2JmqaoSn3lNJECG5_wGmC8BrLR3JOSOzYeKjJW4qHEVqsaDsQYWyRKRk3EN9NYwpQ8IRI4A-v3GDx1tXKu7CAIjOdm1QLppE_D6KUuIP7gGhNI9pjRM6hEH9HLZGsUb3xm5C6MVQ88BlDuLljUWr6AmL_ZQdlUpam-C56ZH0q8OEF_ahTSnvCR9sQ8CsKXbYlar3t8xPMqIC8rkaugKVzr9sKWqTIVruKUA9Zx0rfO6ngDqsBoVya0-ooW_KXWYQfH6dRI8VR88RSbEn5a7xDbm1jP4Ha1oYe1n65-bLlqOt-p43vMlsLofNSHRrabakMUIU6HVWBWz12R1f0-X3Hxfev3Xw18xoVveYDIIWXNAOHIKtbUzxmKmXAj207p-U70k4zhTwpRyqCNlGwwsvrrW7b90kIzOGtKw_zX0f94_KLj05GjA64p5GZHHBN-_71hXDP7p-c8Wrr3qUFFDwmyMn-CLLIrCchZMtb0e7zEONw8RCpvF4bm--O7JANut-NCIHF4UirsP6GoBJUp9KMW_4fNCnhXnc-xhupoSnRcnjsS4nt9cIHREj75hXarujFR0SGmI5vTyaqX2iTAole99HcDPVUmEbUDu4-7nmLMEC_xP1ZXwmv4THVto2_L5Wl5LfGdyRT2Mn0HNFPYfF1uox-7w9SMaqi6KyktF2LVY8mte5RrS1keHM99moqlCkDqL33yIGOrg3GwDzAnCr1PRZPLpI6iU9O2gOo0iTy16yDh-VxO9NyosLhX-GWDJoYB37ieMvPKZJmU23AyU_JFMDTobBRTF97H7DjCWx_55j7soSAbo6DdXdtuhzcw-C8&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.167225&tid=102&gprice=KC03j98eWN0u63O4H5yyL_2dU46KRqhS11ug3icu484&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCCv3yVHsCatQBooy8xw-FwoPhD6W2hIR7zPzKtaATwI23ARABIIeJ9QFgyQbIAQmoAwHIAwKqBIICT9AtHZU-eijtQo05yj7duCearSksWu0y-TXl_rVxEmSExWdOUVOXQdrXKX8CI5IbIhnv2uUTt3zHSI24u0OWSUHBvsuHjvMEWQ9zGRadHVGRy4J5EcQkyQSoUIU6RdIypAVhW1mdFdN1bnXeMuMf7joDfVvYybXhd3Af0aa7D5IaGe9qs3Ymk1A9ZppE4uiKYwck9X8_6VkOJVRE6c-nuuvVSIJzerIsjFbWjvT-8XAVolsQ7mcwvUs8H1soukoqRdLMvczL0xGIXxCKXKDgfe0bnQX4293GtMklTzOvNFDnSlDGnmNtBFJfQttZL-duM6tKT0iNXZZyJdBQw0iVns-RgAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpYvdDZ8sWylAP6CwIIAYAMAaoNAlVT6g0TCOGB2vLFspQDFSIG7wIdBeEg_IgOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJu0kMAgRPAEESCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_2WPpvYG_GXELcFzaND_AZBXMM2Ig%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=b89a9f60f0eff5a12a869099444d9119&acid=35131&data=914VdAe-pFFHkdhIqWfENFDDm8K5SVD7cVfeX0IxcowUpeRtRXYOTfaIXCX6fB7Eo-2PFD_om6J-miDAPR1EvTpdOJE85YVkqZpcQ0omZJJeVhG5_5uuTimYT5ZPLQpINJg8cOU1MLskhvTXsEtBYWScp_BW37aLXsa7vE5kX6I5bfLKiArr2WkaoG1DhUMBbx7l2Mf7I4g6boC65Gy3C-RtcV9IHK9QDnf2_tYP7YbOy43OYUHi_UQNmo-xoT1pNCm0sa6t9ImWrgUrcWICSgyVRA-NuxSwvhLDOOBkedHgxHDnrXIlGqEKtb5KJgxlx5E4QtlsA6S3HSMAi7POvbyfPX_QNBdK1D62YymmNKLlcL8DxSzy82V8-7wIFQxgkkOZmn1SrfbMMMG9MABTCVGeCsplJiHMdo-VZjHZ0j_KLcaye4MYU1tL9AgpZG_4IIJE77q7367DFEBrbvf9xY0iEUZTfNPwZkC6ryKueT7yVHZRwal_JIL6KAgyif3TgyfoB4gvBJkk8fcPfr9zzvlrrBrbqQQoQQtwjCTWlrslLmRRjrRO65CzkEEg0qVy5wYDm8Yzfu9_xDsvVztyKKXHzvGWCcwheL7BTr_WsQI37efr6utna1Zg2IV5fQmL8D8vf_uFUpb_HiMBkFW4RoL0ktEjI6CnHmQIwjWwV9DgniwP9wzd8xmuzmmi05lMHlwBZ6uv0aB35fnpHS2uQthyugyrjYoDzDUz19_JlvsIavzxEsF39HIK9rVVEWLme8HvQnz4LfxT1DF6JcprpJKBzSfP8_c6sQTzxteD0FKQCZIuddYXhCi3vvqKIGmDh-w9r8YcaRDiwe6kwS9HhVWMCrmHDGmRFSCixota2YWxaCTQCd6_z76kcWU_TJeoblSWs5eRwRO0dEab_5QhaAxbPfxM0Id08oyEbLqZx1lAx61AD76qa9ygNm9zkjUpqmfL6pC7d7YMWZ3czAjxWVrVReZomlsNzI_A65mrplnTgSRv5ypDmHQrkgt9f7DQfHASB0qB3cCkUGyGm9QC2bdnOj1lufpzAZljR11MmwZ7ZOOiJGsqxLrANPDYLZz5UaZHErTo9g77txJlOoSZRW7oVJ5eb8S80N_BLpVltGwRrVgX8f25LEp8Iqh5bgMFdxRHadF5jHOQyxUw5r3pByC6iid6mUhhOKjIDf2UQ-3cPPIqKM3lt90PaZGktrSGbz22bJuhB9YSfSRkURmVeAKi0_boKodqzlgN7HvN7Voczvg8IW7g06al3DZGPOWHnfc3jyyOfGmPtrgufnOtFDF41st_DImhopPOJt9qIKPkntpBpysczuyuIIB9DMY250es3H3nzG3dD-B-1F3T_XelJ4fE8KzRWZ606nvg05qJtqoWJ9qY3wzFXClsEFM9YuUBdo6jLpPjicknZ2-cb3QGqsihENb2TjwoK5NlT2i27rxmddIKLRoillDlrqeQ0JifQ4Fj9WRpNyKBFXxZn2_tLoBIywPcKJVwIj21W1dQj89_H--UltHIf2ccJCJaJSBAi0jn5vcENcglQQLRhN-ToQhEgRzkZlV_MrCg4msRm7wxlYM1WCXIRV6P9kWx9nWHlv3h5O-9Jj6c-24YISmBhlAt2Lnr5wR453epXP2AsA7q3RHJ5Lrs3lI42Gu8RDnz-v12uS3KkZhhZ5Y1mByzMUblidnPDftwtpUT5C2qHX_G3riHFiHxQb3zP7fVdbmHTutYqYWcXivO6lFScapkt5VKFPyEM0HDKDgtHU9NSnyDbt3-RgR0Rfs54ivtPcaDjgCW-yegPK1H8UR7Qg&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.167225&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTTi-OLtsK5uEQhMz3ChEvJ924-Hb9ozfmqh6S1JPEMt59IzExvCOe85y4L4DfO_uWFc7m-PBEJtl3RB75Z_rWuCBEdfQ)