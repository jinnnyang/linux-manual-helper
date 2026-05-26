---
title: "xdefinecursor(3): define cursors - Linux man page"
source: "https://linux.die.net/man/3/xdefinecursor"
---

# xdefinecursor(3) - Linux man page

## Name

XDefineCursor, XUndefineCursor - define cursors

## Syntax

int XDefineCursor(Display * *display* , Window *w* , Cursor *cursor* );

int XUndefineCursor(Display * *display* , Window *w* );

## Arguments

*cursor*

Specifies the cursor that is to be displayed or *None* .

*display*

Specifies the connection to the X server.

*w*

Specifies the window.

## Description

If a cursor is set, it will be used when the pointer is in the window. If the cursor is *None* , it is equivalent to *XUndefineCursor* .

*XDefineCursor* can generate *BadCursor* and *BadWindow* errors.

The *XUndefineCursor* function undoes the effect of a previous *XDefineCursor* for this window. When the pointer is in the window, the parent's cursor will now be used. On the root window, the default cursor is restored.

*XUndefineCursor* can generate a *BadWindow* error.

## Diagnostics

*BadAlloc*

The server failed to allocate the requested resource or server memory.

*BadCursor*

A value for a Cursor argument does not name a defined Cursor.

*BadWindow*

A value for a Window argument does not name a defined Window.

## See Also

**[xcreatefontcursor](https://linux.die.net/man/3/xcreatefontcursor)** (3), **[xrecolorcursor](https://linux.die.net/man/3/xrecolorcursor)** (3) *  
Xlib - C Language X Interface*

## Referenced By

**[xcreatewindow](https://linux.die.net/man/3/xcreatewindow)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXw7RfYxYGYZhVVmbSWwf56QG7nJ7vVuwaEampIJ8L3tzmp9m_caCRJJX8yAfdmQYUyKG_MzeK28bZ2PFnLWEaBXQp-BvZgv_oOKedZ-OXI8fHaC97B_ILfFoh2FgL4ARuDN2FbqrbVAQ5GaoHYbDmrTkbIDRRkgDwUhOFa0y_drv23vKlFeHSRN1H2GB1sl3cMWvk8KRIEJ1YAXKPsk_4mEtWg5nfjYMOZUnn9def4XsUHUVjjhvsoWi378YhoYoP5TwiWIg0iD6P7bnDIvSO5H7EHCD1f5z4j0NKTFQfyPGTZHqGPKAHnn3p1Y0OfL0zksPHbg92zL-UZ5C-Xfy1RfVJEuSIHE0Px3O9Q_Njq7xdGHAbT8uWtHBEQCD0-d2CKFaQohVbk-KujigLGOlMHkw6lNGh-YWsM2gbsv86CWIZJGCj2iVGtnqzRqQkSeGrWntExhmWiLg08zq3fElVbzFluNZd8QjfWgc7S0IoEPS3PnOm-PV1a-N-4TZj1DSIKYaOZBeeHXnQd3EmzX1D0dk3N3-eEnl01cIJcuIXNoabONxTRGl418EzgVeXpHtUImMx3tvTvLLMVgjoCgLZ2aym5G9FNQ4H2jVHiAZaOW43V4uq2lrOxXA7E3hnDNpgSHBuf1F9jJSxwARdgNlOWYdc-ZwU-9qgvi1ALQ06x2SQoKHFi6Xhgi6QZq4AmvtvUOMFTz01lWX7BOvSz6retaTd6ca-uXUW1d1NeDYry3Iwrf4TnCrENR-7WUYlgHEYXK-VhKhvMoO0ivzqnZvzKxcu0HNLXbsRafWw_BLC1wPPbQQpVG4S3uCRHbl6EAxhNALp2BTHUSOiqc_v8rL546hYl3GvSDNjMFiJsW51_XqvrJ6zkR97Ue9cpquMs2vd5ZZ9dG49rn8qLaIpQEyQHALYkZzyBy5t7KjxaFzaJTto1g3H_JfQM05ZwLqs8_HpPKaMuHI9N7iFN5BzuijD5zX_0DyOkoJPD4HG0ZvSSKD4dT5D2Gn5FFAb27qsnyIlfrKxTmfOBYvQ3D0-mNIvwpTNwY1W0sJe1IlfDS9IeE-D5Y-_DHdbFpvW5P_AgCjpE0_sLJJLUdtIn9ikr2jR9D1Y6EBXFD1rMOHlo16Ks1jy8EuQfHxd21W7JZre7PaaSJneudkb5VOQWpoaXCvvUrMw8SFP0q2m-9W19hzZncU57nW7p_Sp6ptLSIXDegDDxe9z0NvCrcPbWX8O-8-46Gy0Bcf7WRbvIqLDZwoaURizP3qGR_33uGIxGUz3DpHRjst-EY-BWfbtH0-sNcoySooBckYV3k38vZLFao7FEMzQAAQnDwQ3n1F7lwFwck2WIOL8z-svaNcfL_wMRZieBtxqzmdr_RPXJfnivU_vB_HT5VM5RvzEsC6CW9mtmO1W6qkhfVF4TBK1E7k8PYlfNwpzR-u0uJUz0nIcD2K3yRl9kWRyl89dxVcTgJXFB80FiQO4CyOxJbaFYAwdYJdscSc9Rm9Hn102trNaTaTCyxWDYCAjdA5j3-U_Zo9y2kEi9ORQEYM-f1ZK4mjXYmrp7AvUBJnUO1vdBdTA0hZiwjQGkSWXNYU95N8BxbT15yDEV8MIjFGu3zSF_P2uHcr4vXAk2L_c7vsOO7rY9d5aVzLqmsRmkUCZ9JjxMe39jIEIlN0qhMNa5TIo0m7Ye0ensqvJU5i2gWu286hhsLF8enONYgBozVfoWhakjI0Rq0dYJU2ZhxpA44ZIfL9YZn3T7Bk0-WRKqBwELKDlnHzvZ59it3TD-bpOGbSISjjq2L65rnHV1Np9QzQtiBhiwNv-PeqW6yPDGM2M4u_zkARa_PJVdhPePmg3vuGChUku0iNDJigD0iCbU5KJerXJJhkE4TIvrYPCfglD0M5KLV-azVW0H9uqVxaOxWdDjD0FBR46joOWtcE9RABLrv6pVfrIwg4WJj5ZHvsLFf8p7r3dqsg5KXABDA1zadmiMc-LDualFBWEZVujyOywvmeUucxS_nCAZl9GP3LWPLW7Mtb7JcpMzbYnzZbGQpaeaocDiJPOX_oERW0_IsZyZ4uJlRXYT4h5eOQujJk06MwbuYAzjDzuaj39AcvReYk4o-QBIopHmJIHgHV3WQ0y379Yl4wL_g1SJna5Y2hfjdn16z1JrobF8PS7BoX5xj-DEAx3HgwMxjMlGIVjZLo_gQZ78P32hBaLSKDHdK5CFmTdL55YBuV5Tk1auRptJjyP9KaV02_yoxium-bOTNERAvuG5trNiW7ZeWLM1DZah-fCf3edaYodao72G8NsyWUCgD1pRkp4nRjRLmBPo36vGwmgsNWwX19Dn5miwnur169URZdJUj-rIWUJ35RwI2v7hmeEdxxcxVxnpHuVcV3e0CoFqKDfn6kMK4Pr7XAj8Ydi4l_TKtHP35Yg5plJwim8_tLcL4RdWRzwelQ0u34l_DO4F4hyQueuFOl2uK-sx1v9jdvDYWCzNIf9bcTRByDgNc33jkhQR2cDBjFhXCAVnlTZGUu9juTJkpiW2QQ&opi=122715837)Learn moreReplayLearn more