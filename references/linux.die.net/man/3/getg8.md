---
title: getg8(3) - Linux man page
source: "https://linux.die.net/man/3/getg8"
---

# getg8(3) - Linux man page

## Name

getr8, getg8, getb8, getr15, getg15, getb15, getr16, getg16, getb16, getr24, getg24, getb24, getr32, getg32, getb32 - Extract a color component from the specified pixel format. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int getr8(int c);**

**int getg8(int c);**

**int getb8(int c);**

**int getr15(int c);**

**int getg15(int c);**

**int getb15(int c);**

**int getr16(int c);**

**int getg16(int c);**

**int getb16(int c);**

**int getr24(int c);**

**int getg24(int c);**

**int getb24(int c);**

**int getr32(int c);**

**int getg32(int c);**

**int getb32(int c);**

## Description

Given a color in a display dependent format, these functions extract one of the red, green, or blue components (ranging 0-255). Example:

```
int r, g, b, color_value;

color_value = _getpixel15(screen, 100, 100);
r = getr15(color_value);
g = getg15(color_value);
b = getb15(color_value);
```

## See Also

***[geta32](https://linux.die.net/man/3/geta32)** (3)* , ***[getr](https://linux.die.net/man/3/getr)** (3)* , ***[getr_depth](https://linux.die.net/man/3/getr_depth)** (3)* , ***[makecol](https://linux.die.net/man/3/makecol)** (3)* , ***[set_color_depth](https://linux.die.net/man/3/set_color_depth)** (3)* '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://www.admaster.cc/privacy "ad")[This 12-Minute “Trick” Relieves Shoulder Pain For Good](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=8121f2354e329f907d1b197f7262be41&acid=35131&data=DgwmanhF_u310cQ1fkXwC2Lt0iaJeZFVXqcaNZFKnBbLb6_tCXKMUaQeWxhJvxUzjXF6narM8ESSV4fZbhLoFz7JKCYzeBc_9yxpWUV5HRjELGg7ARNpG_QEPBqT9YCh6EKs7pVjCRunm_MnQ5MfW5D4DNnEE5_J4wfkPM5wohZuY2pwWaCBldrN979k2eaoqLOenu_3oEK1O_px_8453eSJDahXH1WV5NitHXZ4jG139mplSLALp3AL0-k37S0hS_4wMbky1nv-TbZwnH9kBwQXphSSpAZl_CzPjAvJEY7pPHni0R8es-ma4jYLiABRxBZreFpn5CE89dWOokg5foBdUYA2eUoNpeC8I0kyaW3spJublcrrIQsbOEZt92fM-ggOUabFgvqgj_k38GrDOJw31IqKTABQo6FlQyMbyPV-xEK3S7wYmeiAx1LzouRWJdQA9Na-zAB816zC8VYlL0uEbV2uLecYHjLjpwUoeQbTKTq-RFwKXke6xvwfpU1ic90K2yDtHtx9Nh0j4mxj7vpmySMk2GN5PEzJMIvK9ZNagcFzzeLgaBOPogC9lxMANvjEoQw5YqsSwo79zSdekoqZ7_nYqNr_f9kCrQmTb5Sxlg7ptI4BA4AMXd1wFEwdy5zBgkYFRW64mnHsPt4_7XeLBU2G8WtAq7ZpixrOAy5LwYqs3krso9NdHzt8MlFnu2_zP0VEK-Q7SZvgzR-ckMFJMc3ONcXMeyzpIojWom9ldlgYLEmNYUskqIYCXwQTCd7g2vu-YNXP7Xc2yKN0T6EH0I50dizBxnpftslDvYHZ0VOiwScbJO8KOElQiNTnyTDXyhuyVpHiM2Ei_cvLmG4OLRpQhhLcK80OR-zInT-X18kG7_xTpOZwVcezKF0J-BR2h-PILRXSKXnDS9S67HnWn7PNExoD1GqIefI6uSdPul-Hl1AJzaJ5WwvPWwJaljT6zQhUIFxI3yFq9pf0VHs6n5aTP0mJo7BW0mnY94M9SnM3q1zTOE2pefXRAumJtcNjwSt4Yr_fcc8VyaYdn2yfM4NZe8uipEq78ho4N7TkeCI8CI9gFe9JUbiXjzH0ecKsHvpzjl4Y1ued2BT-NaJ-4arsdKnqRLOfFq5u-QWGYwUEYiYzGettcQzepLN7T4jVPvlgxbutsu782chWEk33d5e5bIqx5nerV-avGEiM6YS4El2hpmOe6Ph-_x3y7re5TswLEwf6VXWkEmQQI_WXUEBe8YL3T5RU2zrTfDgcVXXibfMKRVIHQ984Mii20xm906-VjbFfW0sRCU0hb4nRGjaOOE96xPBMihhDZn45LgmVowbblr8iqBvTmjcwcepxKLdqHk9M1P_OggqBiwgK_PlkkGkeQ6dT_yfNTPrPaTCKR1Sj40AZ0TTIvd4pOrOYS1Np9J8sLAFV9YluLxazJy1azuzJIXwzz9fp3BfUUDhCanh2Kkp8rzKMhr8YRpRbyHNareDhc7w9jpphBGnXzXiSkG4r7rJvvZhiuD0GzvmgRIbc2lRL6jdA0ZTpYsP_gqGRLkiiVnIRqK9mEBnmBKBOP_DZFTnudzW2Ca-BxtNNJcrfok-PhVg1nIpSO-frMFtZe6L2KrYu7uI5dXp7mtPFgmILYHVMJiwy3F1Y5q7_qRQ1ASI5ivyDPIbqtmxh5wO8uMzBl_y6VWfiBdg-OXKohc3sImnyIRlOxUPEXeRhB54VSdwF317cvXVlUqRy-iVyMnQASUVryCyo-t2xiISw1gsYOVZz394k_Aub8-WVaUxGgE_KkHifVvmRuiSvRT4Wq8SfY_U4riRZMEsGTCu0SC3sbnTB9xWGDWum3agY_tZPem9J0_nuQjLcxDFFBQvsple3jBDpvfJOVjwJ1fd-8Zpt4kIdHxsV7qCNm5VG_hInUHjag5Xq1SBZy3HSHj1OxafY57EWA2N_a0XXDihppa4rzDKnu4l0HepbTuOXrw2wCSMtgIIWkvpmUWOf3daJyT7z8ri4k7h8XKR4CisHpBC8L_9ttWMNuubyErypF6p1t7VmvOtvvsGWq1vBGur1C5AchjncUE5qSxn5y6ZC_Kyrl4pGs809CYCb2Z_y0kziAkKMI0LIWrFdA5b6ClJs_LMq9vykXBZFenGdc-QXTKYUBNP2tJG3JMeLmlZ0OG6YxQN7esxVlZ9FrOO07DLeU1BuuxTogFtB-CucgwOpP6WyME0QYG5Rqf1hGqr4f6gRLXffs28Qvhkhl_ls6oywwQlytzNqp6_QSA&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032112&tid=102&gprice=1vsfNygb3woV-h4h0wbJ1wlJjAOv125Snx1xcwUsYwU&campaignid=4849826&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCqJeE43sCatzGEOG0vMcPzeXB2AaltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSBAk_Q45CUl7wsbYi1H9DyFGRQbBpzeNbB0dfhcckQCnh-HoeJcp-Dtgj2qGM3CqGJE6BezgXzjgmPLh0fF0R9OXV3EMEtO_eNyY1uEHUQAmekTmC_7dnCK8qMZIoCKtN_Avb4npQMs2DYBeMG8QPseFIY5Z-12IUW2K2B8sgVEXiSbLEV9nbC7KDCBf4crRqbKCkLAanu9KMyRZ2lr90TJJWAGoDuga7AKGE7RHG8lrH8Bip3lTbdvbmB5DAXuPv2tczr8JGNR74XMr8cMD044z737lbpt0Lf7g7Qr3TjDMj4IrHUgQtP2ZwoMlz3gcpyofzu6tNPPuMHs48HpK0XYc8ggAbU6pqSkM3tmd0BoAYhqAeT2LECqAeU2LECqAeV2LECqAemvhuoB5bYG6gHqpuxAqgH_56xAqgH35-xAqgHrb6xAqgHv9OxAtgHANIILgiAYRABMgiKgoCAgICACDoPgECAwICAgICogAKog5AQSL39wTpY2qOCt8aylAP6CwIIAYAMAaoNAlVT6g0TCIvKgrfGspQDFWEa7wIdzXIQa4gOCdAVAYAXAbIXEBgMKgo5MjQ2NDQ1NjQ0UAGqGBcJHC_dJAYA2UASCjkyNDY0NDU2NDQYAQ%26num%3D1%26sig%3DAOD64_3w6RWGp2FpaLJEL1cEDwqdKfBQ5w%26client%3Dca-pub-5823754184406795%26adurl%3D "This 12-Minute “Trick” Relieves Shoulder Pain For Good")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=8121f2354e329f907d1b197f7262be41&acid=35131&data=Cg4cejsaG2NHI8d3NkUkMZjlScVXsQwjqiHN-cRfFu9Tb-pIzPc4DV7U__icB1IbK2qV3hrWf7y2OssInp5YaYp5rFtxSy6yjq3ulAcTpER_hq9glVgFWCFaXLx5rnirmIrwj69N_-v0lKjdE6UYK98wGsmIojAG8RIcwZcvAgC0Qc0i70kk0QRkOejDESaRB0WA2ETNSMu6BsHqduJfyfZ4wRTCIRqS9N_ArvRaIQvEQibQsxdKrBKucfhzhY7MbXuTIpIHyHmkab-QjymOUvnrUaL5A3WBPFFWHEGS7DxEXAKg-iSSMIcH_q3P9vJKTu9CXhtLyWUfmTuxewDSu70DiOCUML5LgBirUEWRohJSGGKQCMm6ktw_IJ_46VmJw89LA_a6AX8_eAfaTWr-2FWgig-V9kkGoJEEWou8vR7wvk2GQPQIJMuIzpCaFBuXzK5wIUWyeWTh8KkfzNPu5I7Yes-12Zc5bR6Avnv6Zjh6AZsVyA068ZN5rYtb1He2mKUL4e844d56sof742R_YkVCXL8UthrbjvqmYcfnz62UMLoqnI61af7YnGYlGb3lzaUtRS-aFe3VdBt8QSP8o8g2fxPKgUF5BU09gbvWC-HIPW3oLZKjCtzg1K1ByW9sRmn2uvpu2b-uSavfTQwmAPkVRsfxyNkjcbrlZ-NAPXlXsF1T2MZpG7XtaIs5Y1IETkwhK3zmz9gDOIVLoQxt2QmvcStaRSevWCODgT9hEo6LwnM5WbXmG0B5fOHWhWH_vYHxcwAZD6AjZEGIqyPqgJKwmR-Vh93SMXxmK5uepZgqnPtdxhVU3QNVzZ7P77yZmJgJYy4CRKW6iGcqlfwTu-KwAmTl5GWDIiX5wtemrTp3S294_iyfm_ETalaiyfACf9WK8BNA5TI2kMf1vmpdo51vXD6Hvlr68hPPNKUMnC_B4XBUqaf3pJktVGeHbmPVBi56gqL3rq8TmbplBx7M3aHGnpqQt82AdBIsJ7CE0mjM1j2dGLGnfuWja3Rr5t-B9noP_oHmLclsdrbTSoZcgShJo0FwkVu3vUGUrFA8bnc-OjbX3zfLxCndBgtag3T2LrQhyM5XxgiTygq3Y1U9gB1fUQUog-Tl8pB1jLXCnYI2kmjXS-qts5M16szEf7JUiAhjNzW6F1OBxBb9eGH2gK6uQdgEhbZJpF3H0_PhEVLYEImTYfz6zHxvAX7BOpfVe9lpz0xbZONmZAfkueJent0xucUXPB_E9I8yI-GkWckyFnPpWv7ZiR8hrBqeO7iYlP00XQ5-Z9nsGwJ-UT5lfdFZx4fTpx1WU06fvq9u6v1Yej0fcrVCcCAmfSpDc7iB6tIFmBNl67KerO31CDXFNx2aN2ktA4nolOeoDsLQrl3QpfNmOasMDBlSKk0LeiCD1XrMOuCK0ol7vEUuU5sM_1yZQIRWesiniPgqyqv-HXnUJgKwcso13jE1FgXuoQoQUIn7dsOlJydGyFN-eV9AmeDgYRNSOIFCK9RLlC_-LQsiw8HK7B01cg-yJbGXkjm_PELsWQMlPB8xDkg4P-qtHZFlt0LMmaG0rmX9QDJk5Kv50H5OsnOuRl9YUxm4RnSOmPbL4ytHZ02Ghjsedt86UkCUkwwkKPOMZ_IsNo_hu9UiFUmQULlBNa3E3jl5QEmH0rp6ojudEisdCy2elWZdvtOkjeBUvRjYgREmRoM3m0segfOBOiEoIRYH4NOzeXX6BdgG2sWx44gc4D-W2mcR-g&uid=mid_8e06cf384139d489573696f2271e8eca&mguid=&ap=0.032112&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTEbYUfoDOrTC8c-EPUQJq3OIPt9PxnpBIGu58yMvH6sWBT56_kK34hm17SPO9mhXT3nb95GehOmJHVbQiSFCfIJUrFJg)