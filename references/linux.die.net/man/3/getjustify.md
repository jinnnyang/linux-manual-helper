---
title: getjustify(3) - Linux man page
source: "https://linux.die.net/man/3/getjustify"
---

# getjustify(3) - Linux man page

## Name

Tk_GetJustifyFromObj, Tk_GetJustify, Tk_NameOfJustify - translate between strings and justification styles

## Synopsis

```
#include <tk.h>

 int
                                                                        │ Tk_GetJustifyFromObj(  interp, objPtr, justifyPtr  )
                                                                         │
int
                                                                        │ Tk_GetJustify(  interp, string, justifyPtr  )
                                                                         │
CONST char *
                                                                        │ Tk_NameOfJustify(  justify  )
                                                                         │
```

## ARGUMENTS │

│ Tcl_Interp **interp* (in) ││ │

Interpreter to use for error │ reporting, or NULL. │

│ Tcl_Obj **objPtr* (in/out) ││ │

String value contains name of │ justification style ( **left** , **right** , │ or **center** ). The internal rep │ will be modified to cache │ corresponding justify value. │

CONST │ char **string* (in) │ │

Same as *objPtr* except description │ of justification style is passed │ as a string.

int **justifyPtr* (out)

Pointer to location in which to store justify value corresponding to *objPtr* or *string* .

Tk_Justify *justify* (in)

Justification style (one of the values listed below).

_________________________________________________________________

## Description

**Tk_GetJustifyFromObj** places in **justifyPtr* the justify value │ corresponding to *objPtr* 's value. This value will be one of the following:

**TK_JUSTIFY_LEFT**
: Means that the text on each line should start at the left edge of the line; as a result, the right edges of lines may be ragged.

**TK_JUSTIFY_RIGHT**
: Means that the text on each line should end at the right edge of the line; as a result, the left edges of lines may be ragged.

**TK_JUSTIFY_CENTER**
: Means that the text on each line should be centered; as a result, both the left and right edges of lines may be ragged.

Under normal circumstances the return value is **TCL_OK** and *interp* is │ unused. If *objPtr* doesn't contain a valid justification style or an │ abbreviation of one of these names, **TCL_ERROR** is returned, **justifyPtr* │ is unmodified, and an error message is stored in *interp* 's result if │ *interp* isn't NULL. **Tk_GetJustifyFromObj** caches information about the │ return value in *objPtr* , which speeds up future calls to │ **Tk_GetJustifyFromObj** with the same *objPtr* . │

**Tk_GetJustify** is identical to **Tk_GetJustifyFromObj** except that the │ description of the justification is specified with a string instead of │ an object. This prevents **Tk_GetJustify** from caching the return value, │ so **Tk_GetJustify** is less efficient than **Tk_GetJustifyFromObj** .

**Tk_NameOfJustify** is the logical inverse of **Tk_GetJustify** . Given a justify value it returns a statically-allocated string corresponding to *justify* . If *justify* isn't a legal justify value, then ''unknown justification style'' is returned.

## Keywords

center, fill, justification, string

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=dbfc70d1ae598dcfbd81c918fb8f9808&acid=35131&data=3cWx0sl10M2CHm9rsBzEGDmVOXWQ5LDfRJg8fE-F_I7Gmn7MVYqwRJILTBbA-3495umJpYFt_kXmOgYTHqWOugmpHUwfK_XNR9IMKpfj284LopWi5skeyONJw13J7I8K90bAuD1kvRkwvhxyRRyfYO1IvhfytVbmDGGCk4IB_pFW0X-TgYl7ifr3WXAlLl3ETbxUGoxsIY4hCvNWmED0UYrNAcSNxK7SmafrSF33OHBqQPSmy6yrd_6hGio6Tyw8T3Z5XfP2Rhh6SYZsZSfxt8yOobvU3UCX9EY2mz1HW-spAcoAmodfIy7Qdg2jETy1Qo8zh04DWBgt0yl1JHeDRs9OmTh9P5B5FuuVBum0-YgUhvbg8yAtnIAGIvbHfSWe1Aafvo9czAbgTNm1qKb4889sVW3ECCtyBsMQF4qY-dtgMURZOw_rzcilRjjAenFuT6RnPZchEFie-7BtGDY1hYmXyKKrI1Y4wCX4aRWR3H6bnuW77yuXGpyOMSa2dFYOR5-Jxki3zPRXDsT4v0y8f1AhvF-Q-4MOEmdTTNpeUf4_eAz0px-LtubQrroamQ48Ukdmb4z4nIaHG2HO10k2KxK_43BYCbNka41CX9CJYN1_O6_w-ukpduy-OiKQ1ORVJg55AigH2eMmR0XFB-D60Yl9A4GA00QbhEaDv59PTJlMNsI-8yp-aXVw25wgM_i82ZBH-9xLMRws3rq-cXyICfDXZMg2Xtv6OVUeTrbipZ9eSHsbpVcrDMwHBZs3R9QGniDvypT14A0-jWhtvg2kJdOkCqs80ROt6iMa40Lk9JtitES0cjo2o5-jrioX2bqcTpIPXV5kJ8rNJOGC5VB_KDQO__NqFdgOUAAoTikoKYqZ7ri-heFB2W8NgrhfIR9hWX4VUg1z2-JSli8XjkuVb_SiCMGq7kK85jtHyQaP0xND0teqSf5lKEQAP0LB5iDyhYbzC98drMmvsk9aTi5PIe6tnHgPxiZY4lkLB8QZMirptZh2fHrBb2CpExA8R_dzoNo4FEzxxh2glVJoxMjz_eahUfnF0g_YZt3A98uRrXeLd9PIXRnCQeRbcjsEwt3z_VQjNF_Rf4PZ2OnXw77mER8c5Iy0wEEl_2f2X20RJ4SSTk-I40sbsD0Q0rcH_6Qondz45EygvnsXvuNsmcvSSFp8iYCZ5p9ge558c5yo67tzWq_qF25xkZF1QT0EmGPN5KXJ9idtTICbXj7sQgTpA5KbrJrB8dZl996El0fbzy0LoE_KYvv-5-8evyWlDtpIyMU5s_Pm2fIiD2tNapJvzlWMM1hbsVOVZ4jHMapBwiwKdSwDTWvtzoouEXjADvkX_OMicjLO3fw_9vV5nyVQobZ4fNu6oupkNPPsrAd692M7gWUsh7-DnDxGX4BCGZc899Y8rtRyx_1vY_MMjCziUx52wkyaDJoU6GDIq980M-Ii1gAjNytmh-RntERsfboQpmD1vXp4ES_ETh_A0OanD5yDFVTqtLxNam6AnhPc3e_p0cR5X9JssvQsyunEaOf4vbRleQ1d6Vdk9kC3-N2ogmVPN9QH6Aop2KNS2u4FeQ60Xjs6F3tufUviXqegimNLee-k7HgD0TNTF2o0jNkz21UqwJlEiJGvR2j-rDNaXZ8A17o6KWaKZ9ys0t2gIZGta-k0tl5UW2EI1jbRBjDmbO28ecbNocsdJ5-8-DUnuY5i5LQJtX_hXANt7X9NJ-2AKuMh2Dsk-WsoyW_BD0-dKCM6zbu1xAgd2IJj84ehGt7mhcG0MdtWMKCFKthRBDj_ARVfYOmn9VeLFUSFRkv7nNe9pmy1VKFWnTPdIffNegkQ4EPgD695cr5HjA7QAmq2EwpR-jcGccgW4VPp3mbHKeTIMpW9qNBL41caR0zROK18BfcGV_i7zztMqB1xIZZ4cdy13ryRRLJB1J6jI17FMcZ7aZtcbGb6GtnoB0JDWuJV5mg0GJR2id1MUiZ8nwOlMwpveaB6Cky3lFf2laEh4usus6483MS7QfFqgGpRdgj6vyapy3k5IPOlpKe0i8X4FBrXqnbrP9vpoq_8Lx03nwSqjvsg60mnll9ne5A4osQAK2x-SaduMCZ1OFvEbs5Miv7PGeoYPW-uL_Ddrtv5AovkHbbFu-SmVqtwu_J1RWQaUHXc2aqx4D8XNVMB9sJwe9JaPg3oiPFH2NxKTdFCWyPmaZ-0J3tP8Ll9VOk6znNZyJCNP0YmCzWS8pcVauni4KpACkxw_u0oahS5mnViKg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&gprice=7_2Y_sROGh5HW4zRELpyRPADLatAz5v9aHq8oDXjr_4&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DC9BPueXwCaqfjOc-fodAP0fz7qAqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSGAk_QOgGOZ7fn7AF3Z53nJb0h3kc7AtZ9mZRpNdo7tlL0gjje83IjlzyDzagDtbwmJtgMCXZaBM6Qjml6njj8UmL-pkrs_h3i5V5_UX_MXabdyE8HY8KpJ_wdy_XhcjnfvBpGW3y6QXPCIzm_VULp9NbNQcrLkxERo-SQZuKJXCzwRk1jOeMmD6ZOEY4Acx5l48mR-wJVI2eNCBEG_TAh3s2oq0t1bIWWNGaUi5ClpLUPe7JNjcSDDllXf4jOEzwXNEhj8K8Mn5gR_ZuXYGK7n-GhO-TYFoWwt9Ln1mWBgRHbZ3ulG7CCp_zCXMayqivvCAL9pjlILEfTiH8_q-KN-Y7sHVYuOCCABtTqmpKQze2Z3QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOliE7-7-xrKUA_oLAggBgAwBqg0CVVPqDRMI_Yjv_saylAMVz08IBB1R_h6liA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnNzMzMBIjTQBIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_22uLYRXqp1UugrGyNCOvb4AWhMCg%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=dbfc70d1ae598dcfbd81c918fb8f9808&acid=35131&data=o3WCTupcsE2XDkUUXiDMkQOi1Ja7GYCI3ylTsCHCFFV_Qbn1pqreD64WXutJ75Jjcn8ojXLKfu37PhA8OvDEZyYBx7OenVHEtrwvuwtVlAJvc-ttrCMPFm0Ke4vatdVwp3vd-yVksBDpcdE5AzdR0EEatir87A92jw49Q5EdM2PpmCS9ycANm4wHBL5M_PqAan2FV1kyZ7hs5o9imEUa1fAJYUtKLGXQnP_9pvhImDSlNJ-GSlI-6Kqs_kaPv2eCRfAbgFfM3QlXLkc_RJOe6IamngbvKkOBfhtz7uWE7TPVwrLsVBrLQyLy0n3ZFcPJMRAlKkUxk4QD14HmOQkqecuZzrXyIaBqViSHwgLkXda4_XsGWAW18AV_F2HsWX26x7fMm6027vxLeKzLrhgSkT9ZmkLml7LuvtAFgDdnOcl3TrPyeelJZdOYyWLtq5KvIQQKAfjrLG82az_OLLft11F41to5ZuXC7NkdB4jlFib_j98iBaCks6Xo32C0XABxNuBaQQHjjpy0-Te4pnFqUbXtz4jXH8HcCFNbKmZ6ENXV77m3E6WFt0kaTNNMjUil9_kCnnLm83uy6QlTikhl3Txfs4ikkC4km4nn-oM1saBboXN2ZIj5A5XVctJ-_a2ADpIzGSHB7ZZ8vtqK0HZ4l33WOEWSHmW7mWb-dK9bDAqkNQBoar9eIGPXMwoXhqlvSPrwo8oX5tqR3TU2HC0mWM-rcQuVsPlX3CkltT6PZ19Ar-Zw3htp_ZY-SvNvqT7qy8OYwlGy-wgOtyhZUPMBuv9Hsd1nYz6EB0_EFP6KKNozdfFwPLP18-cSJD7KIATsmEMjgmYtWJ2zIWNl0EK_x2-1gb_A_MCdFVF8AdLmmYBBzlBtjOTl0B6XhXB2fYmPG_Htred51Cogxf0elkAHD2UPwWs7JvBUXQf1hObqtLFodA2U4LyHiOgJgK4tgpI7iMs3xitjjViq-r7FkZoEpElmMm_DtoTaL8_r6KRjskRLaA2IkUppGxj47KiJaxDtolGnOdW1TZiSm1oRF1CP1Flpye3MyTzeSLBLL2TaMAay_0WUm73IT-n6GiG6x-bV5y_-kNMK0oM-tgEw6XP6sBPkc_fnCX9tBXAYY8lmaoA_zkJpeHvdTh_U7W1xyx5inX8_r_ogmugSC0kYX469-6UmOdTQvCLAwKPVthCd4V7vEkhWO7eeLYYb5GwChDXH0M82XG7kZAa0hRuEYlTEJ0etxzLciVLRhtq6QbKsAGK7GBTD9CW-_DKDD07LYTvU0A-K9FT4yaA0rImV57lW4rbm0uxdAnyLcXaJhmHYgeDXKOjwpI_zQjtdG7PpRL4ghZsKyRCxHOp66jmKi9V2rc37h5VppYLuWPQSeckcZJUNzhfAD_1d9V0-RMqbYs_5IAj6bPc4gBXIVzdCBS7ZpT-rO6UI1p9G-SIRxxAtKZxeKLrwwAcRRiAGQ0uapjpdq_vknK_sNKLj-O3awI6vW77v19wxYtKm5lVMaaZ0_hmje_wNGERK6-ZEdngdhGQBxUkJJFzah4chtg1BBDcl6HhfsA6ZuYj4dyr0KNmt8LVqxf-zjpF09tOrUCpbT3BatVWq8VAzmsCJv5uxGrcWDg8IdjFH3IiqrI6USbLNMP_yTJ_NB8IQwULsITM2jdxLfB_setCoZe1vE_oCKRFvFBwG2kMvmi04m_CbXXmhngptLImUvjDi4tJO5LOtJSsKGJHqlOtDjX4pYg0er0MlEg&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.025866&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT8U6jaPMMS4S3UPuxx465i4mmEZDkjyKTWimw1SeFsKevSOG_PCYgVncsCRbTNhuz7KTGq7mjQCdCk0rzxZwY5piB04g)