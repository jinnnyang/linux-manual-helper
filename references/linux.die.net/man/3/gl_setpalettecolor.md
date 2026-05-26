---
title: "gl_setpalettecolor(3): set color - Linux man page"
source: "https://linux.die.net/man/3/gl_setpalettecolor"
---

# gl_setpalettecolor(3) - Linux man page

## Name

gl_setpalettecolor, gl_setpalettecolors, gl_setpalette - set the color

palette

## Synopsis

**#include <vgagl.h>**

**void gl_setpalettecolor(int** *c* **, int** *r* **, int** *g* **, int** *b* **);**  
**void gl_setpalettecolors(int** *s* **, int** *n* **, void *** *sp* **);**  
**void gl_setpalette(void *** *sp* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-CY9kwanosaMLD7UMc1FCKqEAvKW4f4eyPeEUIRRKTGcEmMTbD06zL93byR0EA7EGw_K1oXyCtlYZ_mmWEyvPLiaa7Flw30OwkofanzTEFqgRgtC3A)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsutvbJK7xXTijumGqrReZ57GuBM-WVjoyUpIN_1uTn2Q6hcpqrZD9NCOlp15UNdXyGMMtaZEnWPeoP-WKVqAaeQtk7twHUU-jzRXB5cC1_BjZ02YAR_wgFk0O5rDOSGNRDSDd0EpheGkunV7sg765HbTxb17-7Ah69UsNEiJEx3OndPOhdYmzOkM5l8oNSLCjGsRYigbRDDbDq4aG_ijE6TuPCXMf_zKLfV_NvvH2ecoKi7Tv6NL1haxGt41mvTWAUF_GoLK8V2dJtwDL65QWXPHnMNJlqgfWqizwno2my-hvKwBlAF7m53VhbvdChFYLkD74XVEZ4IZfKsEaS7rVqG27ZxiXbrLIqsRPG6NvX_vsLyqWhq5-SyRkhDcKF1OGbbHQusrjjTbofJ3V4PtM62Ga0LSO9wnQPrEM9g779e1aC8i2lsV6TauE-Bm7fUkBuBfsUFWt5HkJZTzi-MCciEmY0LlEPT9L6TE9QGnGLD57WDgmN2woQZZPu5hQITGq731yZ5-Jk6tikyahWlFHVxb5HOK2HlSx5nm0xUgyireKfjNhuEYgxbxUx1La8O9hYbY3OCsj3LHE085sHhFKfh8YBuorUPL-p0rPTuaFxnt6Z3ccJXRxBhR68XxLy_JT5wKwFJmX-pO7RbdQkvUFjr2-LsOL0cFeqhrMrrlje1Wy8wPjFJYVqCDc9RGkA0b_kLlqF-yVo3KOdQEZjV2dplcJh_9In6Zppp7GIlnW047cm2SEj5eJtynl9O0wUsgxjljWkFGHwrx6-x1yClgJSdwaWSD-gUhLhjvuZbfojhDaNM3ykZ75SoiHDfA5pMvinUm9Dhh_DSwS88P2cdnjgSaz7pnfmHkQulllvZQOrxZrNmvRFO472u05lsEOtDpvLtFmX_bD-GJ8rFcQYUsvzb23iUN16SQWRqUc4W_CTcuE9fHTtHTE4jXeTgyvUEnDDsPyntxIIWd7yQAUi6NWdzOpCbZ2ilSZFbNReiJOzMdDlJYBZnDQ_f3gqFXWxd4_iPlcO5Rj0m9yuubyWftXb3tI5ydn56PwkMKgrXgr-5dk37e3g3YD9hdMy7o-LMB9VsCuNpKvUD0jv1TidvOuuT3BcfmmLpxZdeFJ9QKZUUxHklgPibuMLNFFm_hnfqIAE571uFOi9VjPz0YsbW3_R15ClFFMythH6eKP3-1VGeeNwIGkKjGN3hHty-f89bNVp_tmA13uU07fiCcCvJWPPiFJTaK2sEUS3kv2dS8X3eJddlVjv_FnYiZDXfHvqa_szMrqfu_MpH_3eG0nJlDUUkkDRrA9IbMCleaohZl9Mx5oh7rQXIZtQDV9kHvThnz75OOuQqFYaHsw3hfJJkFBHtyEUTlxWiYjnDO78c-S-JMuV_s8k-ELsiLlaX_8nyuU4HipyQfNY6NXGrtfDBq_af4agNugraRf7G3lKMfY_-3h_JgRuVctBZJHr_9fCxcVoITZ4ZxF-Q-5Ifm1lahBFaibNyKu3TuHuXsut9dghp65R-27KLHY7RBc1ACVpE3Ij3fWs6F7nYOUdSEGeEXv5YP3wbsUtWejGwQqFbnXEwsnpGW9l9Jn6Az-DltHyN2kviqsIWGEdLj-qbaqtXu1FTPTCjVrNVok0i_tlfh_isNt5P-8RmxNWR8X8TPtXLeRsahlsWei53w_HqBs4hFAukj0ukDpfTfNPeTes5olEw0CImow7ugkZVgqpnzbJlfgqnIQJonzLMsZ0a&sai=AMfl-YTcCBvU76OvzZOI-KQstsFt6SbZi3TGzsZIQ8Yj6280FXaTAW19A3yq9ToOJ4EWUox7vnkEgTjt9r_fyTMT_-CAsRsEB6XYYeiXu1vyiylAyLPwZiJ_iz6fhhYUV2zsNgyr1txTZ7mdkaOGiRVtVqzNJ8GMjXZUIniIIBgaP9Gj4oWaxWXa_cqgwpyvAds5f14kkRoArXvyJbXHd-WUXuF3op87mieuyCs18Jz-0YEx08Tt4gTg3mTS0XtSxCOX9kOaV5lYxqJhC_kpDuy9QAPYa-tucssk_jH-zSZtNP1AGvS_6kqrnb2h3tu_Ucxw-89xsrKJl6YSbpzTgzq87emEF51FqK1C_ccIDp2-Qc9wZub2UmAlhRvhx1FzHkKrxwdzjL3tI33qqck4hzZycbJsTGJ3_BxedEvBGB5i75vM3nK-5ruw1pr8Znp8ailbg5beZ990J_-ML6wziKZbf9GtNV9H9vBGULXj6vaewCfeYcO-mGtkD02bUQC50i4w5cnoofswASSIwj70mqDA5MiTUEkGuXbe46NpC9aRnt2uH1Cxn8N4ZwLpf4Q2cMrc4fOi_3qycCKgPlZFPgHnw-X-bf7aL1svr3yQ86bEvNSv6LwPGgXmcgFaI1aY0l3ZUfk3k3Ix3MA3UBM-QMYAyO61bVVYdRYexUiTfSIsR2MEc8RP6Me6Nrw5jnfek_0UWTyzioNrGQhiYZmVsg3SLQt17zC1EgmFvhk1IwUDagcHTEuffurD8RJLD4INq46kdUTPCsN-IfVlOKzTzUAu261JmNBp2c9bU9Nth6iIKMDe4bkJIOg0ksQLqmjmqx0oaKKoX10&sig=Cg0ArKJSzIGySAE3UOaP&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU_DltRTyosQN6-dacrN7nUufJxOkhiXb-UErg_kY6UX5KtGlFXQZHWnAr6zIOS5Amf-F7SOpQoK50NO9osnxkmYZjwwUNDADKfA9QFyhIToF4JkNy6XAJjYaCLshKXqfVRioe1QeU8TKY5SX9TMXUb7Xcv2lp87OeXYgoQiBK4cJepm7u1PmXJ2_Xqs0O9rBLOxzWIqLGSDvU0JGPfoVnm2LynersOK1mRNymXiQ7rZxoVsHCCs4foY3C9gV5BpZ3DZF7LgwbJM3NY45T2v_9wC_-CfnFh-wHaj7NCrmDMMbzYXLWLn2ZgklXhoJ7kba2Zfu-sQS9xeDsndtyAeAwrgG6FQ-K0j6UyeBvJVw4XK3aNnmszJ8sn1wewoXgD_D1-_xMo6Wc0WV04SFXrRiXNbdW27Oj7p_HR_QPUPG55pEUjXik4_6sbQWqvqr4C-xa8r-hSuf5QehC8uv711AFaMPkKlYJlm9YOgtvcetostTyZhM3lOCQ8d-3LT-cR6Xoit6Ub2tTjT3QB99eKdr3Qe1VNHI-92upsH8xep-dPMvkUmXUPQ_hqTxCmY5bFTxoa_UD9N7_tDztRWzI1mb4tOiQKFKfbTCKimV5O58tbtnVn3V1L9Y3QLn5fTwIGUIuGs8xltsM_5EU605pTW-qMXJbUVuLbF059_I6vBkWNwSZ5cTdaR3hMbd3a7H4yNVCf3J39vArZJxKz7hFzIuI1ZvD0meUeVANPQ4FK6pJV-iVgJ9jL9PGqolUVzdU57AYWIBSHK2SPawqZKOpnSZvAQrkrqSK44nRH_ErUO64bC3kEYBx94JUOL2rBmP9B61XgZFVQM7eeQBu5D-5t1Q8XDzHBCa5V-D7KPWGy8zgUcadhSg_6kJRzd-utJ-IWUl3Ln9bbU4jVGqjc8-i12oUQT8_GyhfV6uy-JTf68SQWY2Z9kCgtUDqnCWH44xmneByRS_d1cXWrAKIFaqD1moRAK-c2K1ziO6kU2LKNYxXoeKeKSGNHXUPih7aqwP-j9iffPbNBrtwmazACLXWsHblTmQTsQUcOkhIwZbWTnRw7iRkbsjt-4JC0EJ7dzRvCs644-PgwtMprIxXM2xuKB2cjwAp0vyj4o7OWiFlL9B8GpKesp4-JrNbQdOeU4AaNwfHSXK8oNXLlDUm4eJOn1VhPzcFqCUbCAq06laenJhidSGUK-BWfufyf5NJwiERwv-ZVGfQJD4Zvi98J50W76tOgczqTqgN8cqFaBspyTxbOKTTOD7xEgAOxpHZDzE0v3F2vH56vbNCNypo_3Hw1Z3azhqnMzK58dEfSF-ucvA3BJHnyVXHqP8PW-lxfIIPoKC7HG1eANPv2cw4Jsi8wSSD_3r3y_BkOi6kHWN6F_wBROPuoR2Qf8YocwngnfmFbkfwanCwViGKI89suAKgnJzjU-FSnmhb_EcR6fJ1ye5BQ3HUsvGOUv9cI4KM0_7DVWyDAs9cVV2kRLsiVe5SiXI8A6NbOq7hlbggQ_Bzi3lqRJYqcz2onD0FUyXfeyFUc887KFbOAIDgVqE_fVTNdcWfSw-RREqD6H6e-0XlgGmqEOIF-3e7-PJek4eTn1rvyJaHJc7KNFr03JinK1xfiVyYxKNnXjJ15K-8Q21R0GWNU-l38h595_cbDWDesjaVUDP0uxEh_1ebZU76pp5upyz2-vrfdrPZG0yod7x76OXDhG13GtUgIzcKpLC5UXM8YwqnItCXub7-8z0BbSM5ci5Kmr_v_gyJxZzkeBpSXe_lF5KrVpA0OsitcQxOy-dzNKk1J-Qyt-G_fEAKO4PA_MXsIGrZPF0YoVyugQOhlw-hutipFzVBrGjHr_pS8UPOVE5o7xa-j8zbch3poFI8hh_LzBMVFJpgGLfvmu3_ZhSHleT1zz6upfXbNwFFmjr2KJqoCFfhTdAPfyhl38OfP3vCwFsNbYWzvzSK_SmOMkKdbtPOBMpLPASLjq1EAvWpR6Aq1N5lnNxcB6UkIIyzhd4lE7DYSrNea-DIJxaaAwI8uNCnQQmd8nsGOJi1cCd1KeyexlL1wF-V3UsKY-Oq_ZSZKg0h4CAxwYZKL3eunxlSO2qzRJTT7oLiEkh8k32w8gB95UwF-dY-FqzoHCCITvjO_ObvjC8fhrxVI23wC8VEJ7z83anQbKLgWMwyAEkn-K1L-W9URUlpHLI548nwXPpZBmwKhP4yQ4DpWThXlUTeGYIquZp7U0fyyXbWrnfoxG_atSqkPmjcFWxSWV4YBgjfmvoGu1Ksrk_2J33YcJ3-mmeD2rnzU4gf9hyGfUrH-HKgHlw1zeLlXZPJiTlGLD4wxaVQqJo_B44NI9hBOgXT73mpuAt0WRW_lfdLj58cPM2iV8PzJRXpmSEJZONqlUzgMjgY16MerCtZbIhKK0-VTZ0P7GvIi-f23STwGhby4y0s) **gl_setpalettecolor** sets red, green and blue values (in the range 0 - 63) of color *c* from the color-lookup-table to *r* , *g* and *b* .

**gl_setpalettecolors** sets RGB values of *n* colors starting at *s* , which are stored as a table of groups of three bytes each at *sp* .

**gl_setpalette** is equivalent to **setpalettecolors(0, 256,** sp **).**

***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* might change the range of the colors to be set to 0 - 255.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[vga_ext_set](https://linux.die.net/man/3/vga_ext_set)** (3)* , ***[gl_getpalette](https://linux.die.net/man/3/gl_getpalette)** (3)* , ***[gl_getpalettecolor](https://linux.die.net/man/3/gl_getpalettecolor)** (3)* , ***[gl_getpalettecolors](https://linux.die.net/man/3/gl_getpalettecolors)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_getpixel](https://linux.die.net/man/3/gl_getpixel)** (3), **[gl_setrgbpalette](https://linux.die.net/man/3/gl_setrgbpalette)** (3)