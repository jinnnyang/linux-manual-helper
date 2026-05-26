---
title: "gl_setpalette(3): set color - Linux man page"
source: "https://linux.die.net/man/3/gl_setpalette"
---

# gl_setpalette(3) - Linux man page

## Name

gl_setpalettecolor, gl_setpalettecolors, gl_setpalette - set the color

palette

## Synopsis

**#include <vgagl.h>**

**void gl_setpalettecolor(int** *c* **, int** *r* **, int** *g* **, int** *b* **);**  
**void gl_setpalettecolors(int** *s* **, int** *n* **, void *** *sp* **);**  
**void gl_setpalette(void *** *sp* **);**

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-B0ptmceY7veB3uF_rgkXVob-qrl2ej3Jtc5AwZr9Gu547MZsItXF5x_OMRqCmmYEZTPi_kOos_KKvMQQZLB-3rfHZJCR7NznrBOWiTch2vKUbssbA)[![Advertisement](https://s0.2mdn.net/simgad/1610342236209154600)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssEH_uJIrzXT_XIgsOa1gwGTQxopFoAef_rOPDx2tIaHjU77iXno2X0CSiTUti3v8M3wTNOI2BiDIonrk1p2fMqW7BvYUYStdLkdDmSrIUR1KIlwmObLntLLNFG9mLkq537AsiNnAyOonzgdI4MH35PqRDUpgvjrRauo3EyHqLHXW6RK2ZPuMX0f1beMYnMuiFegbX4IYhB7-RLJ0hiP2r83a9Xx1_-ZRVMCVTELDIY-Cg9OqUnHa-xilHvJnSP0_xfW0QGWoxH9g4_U2D5e2R3z-bMjDuzMpMQ09KaayeIzV-rDQNCN-XGFKLXb4CQkBsjoTaoMULZx_ffxCkowBBl6pJm73UKy_LkNnyqQrkhWPEFylEXtkEtgACgq1YnfK6NJ_SyB-9mBP3ht0L6oKgrP2RwAsmFzE9HAiFrJzR3qI9EcdFmjrtvriUwXHePzYsakQGlul-JWxuCorz5LLM75_uiXuNL5w4tRNN7gXpCxRA5yIK_IP0Wd0WZKNrMlmAsGQvz4dUvuQNhsa0Dqzuu5f6huVRgJaySXdV_hdtGNUN94X493HRRw1j39z-p1MP3WYK54tCSYhGPwLTBB5_rckR9lvjk4cY6RMGCFoMARYPtPHi0CBkC2cvsNTsGaLtFqQ324J0gwLfmBGGd-lfNVMWTszP6hsW_B74wW6oLf-mRBQvW9YwQyLXSwuxbjzriUG-aocwDFh0iirG8RP3_fON5A_lHalLRaRqqfOslERJMnRzD8oJ3MQikwDqpmzep3E9GgoXtlI4p17ImbUeT9hve-rzC-B4hQf1s24yKSHSEg6xj-WHDTrDi_GGAsG9mrOmyE8Up02lzKL1RrXiW8DnPhYuwXqoOsShYuDzdoJ6-cfOnNo5f6LtrAYXsUQ_zUB_edx55uvFontnNPAtXuiTIWYRK0ozyBmA2BSOM7t4iBO1yJoQFWGrA0DAiHRlEJ6jBVjRE9SgkqkfzG_vErCK-XnwmNh6cXCw3dgW0FYI-BRwXDHBxOW-gpf6sN60whxgCqu_eGytoWrlvwqjLl7dhzRXa5IRcTW1lqbSTsZ_UO63LNNCxUXc0ngjG-zP7GZT_kSNQpoW4IDEpQbTgypHlBnufgZczTZWYnt8XT0MUBm_KwINVlxQE2la0iKMUlYkHYJhz2399fNPvodwUE7YMKwYXPwvc25XvjehrG8GLWQToaNsnKK5_WnHrnuJDOcNOfH7FDLH7LhA8Ni8dfY1eY_5gos83Wo1QeyNIhj595PlUcTLwOTiZdGcmpFpmvWbmT8uXq4OZrNP37BHiHIYm8QGTdXRT76zhwA87JKZP2Wxs-irCWMIj5w7zrB_73CDUxB4X9_GRQE-9FDWPAugL3I1EqfHQFUxHk4zqT4hxyg5irP30RDGSmSDolcKcejCGGnxuCuGWtLdHYsMiVP0Y5uHK8Uukdcxg4denFijblOZjgHpMWdracdcrkTxcIAH9QZz_qOlxzGGBzhvT6qbwHMTjSqlg4OIwLAuvzCpc-yRB05dkdCQkPEEFSzez4qQcjOx-mLmYD_pMjBfVdVvNPTmUFYvSkTXDpLp5-tJ5Gc3k8uOBsHjKdORnTNl-zLiNF38NCeP981lwXm9lXWKWCKQi2uqlat2sfW8xpEPjqAOB-iCW3cD0COrL6jN764D5JZ2Ni5_GnAEQPCQ7ecVOwaTmXeb0OYaa4Pp4MHllv38MNe_yPQxfoeF-vXobYbcoHtYOIKJF&sai=AMfl-YQ_UzsHpvDUtH_fkWp4ATXSC71PKzuWnmXImh7fII76GiMGCoCgt6jq7_sZGWXVw7yvurcAW1GEEnq3BJBgyOOUiefTg9IyIme-EV4JstvjyZOQ3FFGHJAvvzrinvZ4Ai_3t5V0cZqwmU2N5xSAxthxdEkUJY8Z3GxKq4apT8kP-WzykOAcTh3FN07kn_KSPaaDw497NsvAO-jskQuOQooVgxnQMoa8M0pM_cROqsDRyaqJ_f6kKMpvwR4iC1IW6ylT8BmHmjwbbbGukZckGTZlrY_geWSwAb8Yh5miMRTPpkIB-iPXbrKA_UQ3hxHIZChsWTF9Oy_OhpLim1Yw6JSVv4i-dWpHai9dM7fy0xKptoIrL0_sEkcSIAVytm-c66lANZ2vRX7zOhDCFFHzna6njI9yUpr9J2kCG5Eq2RVTnL8dyliXdg3-Oe1qNf4s-h9YgJVeHaKAzwF6j1HezoRc68fslpXCqfpYaoaghTO7mHG2WLwBUKHekubEEwaaxQahifRqpTzfo-b1VG08EE2ZLobYDnTLsWMwamYP5xx_zIoys_ROp_swMRA6iKC-W1cpbAjeH3Q-MSnhQlSkO9TYjcl5cHO2SJgwdouQ5IVWFVSjxiNwrcIfKqALPaoPz8A5X8fuvBOxAzmEHCZkZUXGULIWG7FL_K44QZroLGdqJAu7sFwhLGC7-O0se_Zumi4ga8SjTmBGHFt4V7NZJsEzX16pQ6qRST9Kgry3E_gPzaeOHbYd0aqao3q_BzaefFSdr2t4qVK1yeafWGPaO6AO7QkQkzWm_UEU-gkrr-RbUZDtsNGYyt32KF_YdciMHZNIZig&sig=Cg0ArKJSzNvpLJ3B44AP&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaXRuc2xlZXAuY29t&urlfix=1&adurl=https://www.sitnsleep.com/search%3Fq%3Dbeautyrest%2520black%26rows%3D1200%26start%3D0%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23822624595)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU1hKjMXmOINTLCB88rik8cgT7FoG-P_L6bWRVqwJMMnCUmHD9CE50kJnBVsavAoO_gPMgDDHhD26UpFBr9jklBy68HEcEYC4YPYUddgseNag9jdgMwopaQr-GEEvTa-RecftyO7_xifXf4mTigCe2zYOazVSkbwpRsro93NgdPUNxkGSyHJ0qACzPDD2hdrdC9TwSxmrtYdDrbTywW_N3LR_WvtIf3a2SMkO1X0I7WehzrjSTNPVRLU2suxC5lI6Y5-Eq24TXNgxOzYFB6Fu2A5dSQButxjGIu5mJK9pUV-_soxHyMYHaeOq9YUhpHICJWqn8OX31vnrmGFXyTojKAS7hFhfTfXD7rV2FRJ60V0BWB7C7yIvkTkPSBKTna_kY6YR8Plwxf7IxKQvx_LaOyUHLM8kp7QoGN7qKWRAoujSmMoWwTbgYO7Bv5mhtR0VEwasnu5hbHBQQvQRGanJ2lpr05xnZehFcy9G6jCsYVvdxrHGPjtXXWA4lksxjpZluL2rUHkMETSX7p2L6sOttwQVptjZDOlFDvIdmzih6tsQDwH6p8IdBM0GM55MbSNmFjFhMfMEkFCtyAPWPQ3670TaDHDjuvzqih7lKB0x7DmuVbErQE3OFqlvLZQhLyFvIHGQLcIMtFtEZwcFGujEpvWbv0fXE3XATDz8ZtoQ9cQl9kgLkcwZaWKZ_S0yaPkzepdJCJKDXHRGkQm7xgkdXLObAVZZESXw80kj4nVUHC1E23dGsMpBAGxNFERtVLQl07Gnp8-U2RrjRRKgphfyfqA4TPeojM2-E_9NZ9LYJ7O4FxhahFdIVJYJsE2oWm0NAjLUcbBq0wKgDIyRthfDmHgWu6mTqbX2H8X-ewz3_XaQokhuxUW0gECvbAjptga9awZq1TR2h9eMwiN7pryVuG2SyErHbAIwIp3iDTI6iqLlzdgyiSByv-qaujv6ApW8Kkp7ixwdadDnAyWPyzDpevTj31PxVDT3DLvnY9vx59mAqDckuAoHUKb0uuqaHB5sE6dfVwzc0PWmSA4Vwg0AKqBR7Zl3vPtpRsR7e85Gq8Gsy47tC0NltwYwcAlFnF6EO2uOorPA5VBtj427Udi9OpAZDpaV1MlFbHtks4BhKEMzY-bQx4YQmhy-W1urXLbZkH3vEQIXIDENqtnYmN6HSPMRUtao-l74c7fbYyOpWb9A4OvH-iXnTmY6tjMJ9iWzuGIi5ePZDpJAHBbx7VXwVzODDN_mooFSED9nevXqIZgo1aXIDMihRxjolndIwJkBXOy3LUllR4zqOeGXVMFMtH6g2K5ezGzM7Y42YXeCUrxQtVpUrIajV5Lv9RL0Ispa-AsGjkb24hGNUYfd5pLJlOqJcsX4V-sIcbxuTjj08eJAQ5jkhPc0nwjSI2OtPpgmgiOViGsZ5tkN3yR92KCrvBibXZAKWgk983Rskee5-S1fPVLAPrQSniHAruhNkjL1CnahdXamt_3-NNX1vB3lH8uEQr7eWA8ZS_YWahAmUHhCq7vgJ8uqf1ytaWiB7fgeouvLdn1TtMym8-ziXEBEpl340lLg1EtKIFqOfgovbSSayDMUYiw3e3FEAbFrb2weBRnWZxvj3qeKAnlQibGcZ11tzP5kw3NiddfwAEnoWO1lvUz7iiHsPZr2a4OIeS4l3Nkmd6Ep4KI3eTW3zymWwH0Oxah0maGOtTnoQ45ZStL7gI0PIHjnxwNy4OfZfX91wtjCjf01vTrC-uq9pzbdAkb_EEHqHvOULGLzs9V5sEk6Nv6-5CvZYfHxOr5NOUIxGToAH-3_r5GWkfmk3jnjC8Oq-ynoCwtoIH7kAnC-mV050PRKj3O9O9LerpB4xmqe1d9lDACX12LsWPtSyIU-RwHx1BUsnimPKtuE-xOrpO5k6LuBkJ1GULYVriRyDRJaAIlY947AiqaBJMu_5mzcu7NyYQSpT_qmP4kXrcFXM8UuxgyIX3kX1DnbH3MId0TkJRWq_KNTNR5qvk0DuKAqxAzfhmYELlxyzRj8VHKE1QR_vUBXxFc6H2TeYmcvqsrnNPbZkVGpBUfVEZxR7F4kEbR7DyfeqhT-VNTSEonJrd20n_3by_lUDgps3TlCQKlTT5mi1A8PL8jbPE9fmwVpDuvy6kUqDVyMN76mImUqOaGAW5cVNS3MpKf4pqO8J5FglFX6jSpoBCfgFobvKeoEFmebAhVLiAJLYRtLmr6poWKXMwLCIl8H1WuP7Vl_SgLDb-RaJ5HdBRKfmN_YkulxVvJaHjO5aiOwVNEZ9N-tpOCjI9hOkdwz3z9OkbvBGWVu9Ofb-rarVqZjD6MEDb1JjSUNnTRi6xLtCkxRIYWBLl8Q8VqAYzy3bFvjmoipCuwVPRetUSpxIk31xg6_2BN30hjt-WxxBzj9h5b66h6AJ6qqMjyZccFvGbrMDVPYmPAZk)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSdc-tYwZHLwSbQ877RTyypJs3yNkLxAvOm5Wl3pJ2igntDjgokQPPoEnrgfvcaaA2E-n8bcbt7J1CwLb6UxmZxMe9sKA) **gl_setpalettecolor** sets red, green and blue values (in the range 0 - 63) of color *c* from the color-lookup-table to *r* , *g* and *b* .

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