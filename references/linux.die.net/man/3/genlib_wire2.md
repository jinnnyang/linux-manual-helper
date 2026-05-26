---
title: genlib_wire2(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_wire2"
---

# genlib_wire2(3) - Linux man page

## Name

GENLIB_WIRE2 - place two physical segments in the current figure

## Synopsys

```
#include <genlib.h>
void GENLIB_WIRE2(layer, width, ins1, con1, index1, ins2, con2, index2, x, y)
char layer;
long width;
char ∗ins1, ∗con1, ∗ins2, ∗con2;
long x, y;
```

## Parameters

*layer*

Layout layer of the segment

*width*

Width of the segment

*ins1*

Name of the instance in which the connector *con1* is to be looked for

*con1*

Name of a connector, or reference, used as first endpoint of the wire

*ins2*

Name of the instance in which the connector *con2* is to be looked for

*con2*

Name of a connector, or reference, used as last endpoint of the wire

*x, y*

Coordinates of the segment's elbow in the current figure

## Description

**WIRE2** adds two segments made of the *layer* level in the current layout cell, the starting point beeing the connector, or reference, *con1* of the instance *ins1* , and the ending point beeing the connector, or reference, *con2* of the instance *ins1* . The first segment is drawn between the coordinates of *con1* in the current figure and *x, y* , and the second one between *x, y* and the coordinates of *con2* in the current figure.

If the endpoints are connectors, the indexes *index1* and *index2* must respectivly refer to *con1* and *con2* . If they are references, then they are not taked care of. One shall notice that connectors and references of a given model should not share names if **WIRE2** is to be used.

The *layer* argument can take the following legal values :

: 
  **NWELL**
  
  **PWELL**
  
  **NTIE**
  
  **PTIE**
  
  **NDIF**
  
  **PDIF**
  
  **NTRANS**
  
  **PTRANS**
  
  **POLY**
  
  **ALU1**
  
  **ALU2**
  
  **ALU3**
  
  **TPOLY**
  
  **TALU1**
  
  **TALU2**
  
  **TALU3**

## Errors

**"GENLIB_WIRE2 impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to place an instance inside it. you must call **DEF_PHFIG** before any other layout action.

**"illegal addphseg : x1, y1, x2, y2"**
: A symbolic segment must be either vertical or horizontal, so either *x1 = x2* , or *y1 = y2* . Since **WIRE2** creates segments from relative coordinates, care must be taken to follow the previous rule.

**"GENLIB_WIRE2 impossible : same name** *conX* **, for connector and reference in** *insX* **"**
: The model of the instance *insX* has both a connector and a reference that matches the *conX* name. This is not legal since genlib doesn't know which one to choose as point.

**"illegal getphins : instance** *insX* **does not exist"**
: The instance called *insX* does not currently belong to the figure.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("cell");**

**GENLIB_PLACE("gaci0_b", "r_addin_1", NOSYM, 0, 0);**

**GENLIB_PLACE_TOP("gacin_b", "r_addin_2", NOSYM);**

**GENLIB_PLACE_RIGHT("gapgn_b", "pg", NOSYM);**

**/∗ Draw a segment ∗/**

**GENLIB_WIRE2(ALU1, 1, "r_addin_1", "out", 0L, "pg", "g", 1L,**

**GENLIB_GET_CON_X("pg", "g", 1L),**

**GENLIB_GET_CON_Y("r_addin_1", "out", 0L));**

**/∗ Save that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phfig](https://linux.die.net/man/3/genlib_def_phfig)** (3), **[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[genlib_copy_up_seg](https://linux.die.net/man/3/genlib_copy_up_seg)** (3), **[genlib_phseg](https://linux.die.net/man/3/genlib_phseg)** (3), **GENLIB_THRU_H** (3), **GENLIB_THRU_CON_H** (3), **GENLIB_THRU_V** (3), **GENLIB_THRU_CON_V** (3), **[genlib_wire1](https://linux.die.net/man/3/genlib_wire1)** (3), **[genlib_wire3](https://linux.die.net/man/3/genlib_wire3)** (3).

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">[](https://www.admaster.cc/privacy "ad")[Draper Here's What Local Experts Charge For Gutter Guards](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=136adc063bd8db1d9c42eb15d3816265&acid=21238&data=txPpGsXDoDorLWCWI8k5CbNLZ0W4zu_MtDdWFUnk3inoSiTcbVQuQbM1RoIszb1cm_khUM4fsPetoGgefgjgxQO_W5_aLuwy_PpEdpg2c6XYyvpb56E9KLkwR5tSNpz_mzIbbNErtz05pBN10cNcBeRRbWGWVO5zQSm7RPrBwv6vObmAQxDGetS1SkKT6RMV6jyLX47ha_r5vFJ_Vh84BXRi5I5ObE3iqkWnVTngE0RkjvdPeSyIx5LBGA7F3haGF3ee2Ope3jZMtUU77z06jCvihVYaanwBt8CQG7542AKqZ6uTDQrsstboKj4I0ykulsF5uY4c1aQaWDZmGBIrDxxhaG00UWpAgtN7VPgkksXbjdMn72_spBpC6puHejlsWdchcXtga4onWuyuYYFwpJjqPSicifEwzW3ouSJYrkq3qeZVVEq3ZfQmgAoKHY9dXroH6-7aowMbOVcDyiOfPoLJ6ejcwZn0CE_Fwq9aZBmGumEBJRu-i8UZzsC9-lsFITB3yqrqBWNrDDoiwy1bCWbCb9BBjaiHvSkUb9riLlHjOoWeYwPEMYCWxcrWgo6mJYDPVuOGBEbKFaJsccaZR7c_RMNZjFGW4rhtjLqWrwzXkQFTcj043twBCcSuZ5UFpmS0hwhBOfOArirjcUnZrIymnmDF09TtDvQAehQob22ree6xWLLTmnt0ePqafV2tLImbqD7teUL1b_2NCvCJV6M_vuOUbxbg4DJ7RIPt5viWS67blUH17pMLU-K2158uTpt13NTy6f0tU8VM7bzeyw5xg33SEbZI7yOLkn0kOIpwteZbd56-TTX9wwnpL8wgJ9X_7ShKmRBVwUyGZPlY-oNDEPKdYeC1RF4lMeUJPV1GwfvoSAvD7jw132gJkoRex1oDPzVP2nqX3U13o4L4OgUUDXMEFdArv1iZPrCvzR5E0G7mISwtaHJp1aYgffH9hWuZrO9WZaUuw3yw4P0XfDveM79BbZlICktRRGiCXZyLGpCoYZgIn0R_aEB_by6EougLsBOMEi9ZdKvzuMKudbbPEeWIIUit2shAaRlXT3XlK_AwSuW1tuCO2nDPOXopdQL1UnvM__oK3lFZOaS2hgDSK4JLgcy7WWso8PDelyMaKpp4XePqMFMm0jr1lw4nEo3RGCIup4JE-iI46ocHk6qA_3uv-yXXLdmLC_x27IZUd1wvZEVvCsXcCsmZnheXA8Y6imG6aqo1qd-jhkEVLQ8jXH9paEMl7aaZ23zNMOG2nubQUEYTEcN_NLlN1fcTIJrxMACxGSJW7sTUOfj-Nxvdeubz_sBIYUuXxFINTDhM-ITcpilfj3cClU2zDhw54llI9mgX9MSDxUiXKjYMHBMHTq6jOZbR0sbdXlbXLI3-FXvFFIzpwSeaZO88tGyj2hCx_MdqkwN4y_GCXMEi7k-6YX_mtVLx7rrTak1Pbk1zmMXx8d5hCdy4g4ilmDsslsPaEIG3tkLsRAZLkd5QpTsL8ppsRMSP3JPfqSJfcyHUYcUpd6sepT46ja-0ivyMbEFrrNHvlhyRS1Z4ooAEtAykQlS2aW5N_sOco--tn9ooA0N6UmxmLMTPTmTe16yuibphYL5ZkS-Ryf6S0PtaC8LS21k029GMacxVCDPoiuYmj8atkvO4SY6fA7P6V08B8q_sJqIciN-z9APoCqoX_Ooqc1oWlOagZJsX_v5634Omt7M24gwR2vbeDZQSgBWELWxVB53a7pXa7BKlbmeccxoSDoiCRiIRAx3TZfMOK-AjVD_zsfEmdWteF7RGBcPPbPL0ul-u7lgs4YKHvJrPvj4sCsTgUAmXXpjZD-QeH2LxGZQGAvUqp7Zbajk7DB7pNPatn8y1BgDhY_8nI0KVxBDpgQSXckSj3xfS_JHYmh0uCgyUCv1gV5rKC-UOOTPZ1iArmIiOT9NR1jIbRIyO4kNOFOuclIgdoMIguvK7InYvsVGDflXunph6Xj5TQfLmHNOprjVoqvP94GZZDZLmISK1MIFl_JtqpF3LJ7iBC-7pX9VJE1YHe_F2RkwNvY8wtkJ9emf6-QwkSYy5TnARX1ezc43zVOyVNIlDG1mRprmV3rmYakU3D8rqFjZp0Vjins3MN9FUYCyHIVpkrv0ASs-m8dZUeyhoyb5wlTY_Tc4vzMkmKUDayOnbEx2WI7vT_sWviazJs0k2oQNmlZvpTA&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.173993&tid=102&gprice=10pt2hSTeymuHDtV1eAtrB5upi08X84AAvZjSiOAnnQ&campaignid=5079861&google_click_url=https://adclick.g.doubleclick.net/aclk%3Fsa%3DL%26ai%3DCB0j-L3kCavW-LLSP8L0P2LydoAqltoSEe8z8yrWgE8CNtwEQASCHifUBYMkGyAEJqAMByAMCqgSJAk_QzlDRbPzwn-ZPMTrRLPJSCxV0_EpSnxVcHCjErmwvyTcmX2nnm52L1Zp_R2b_9z17ssVib6MDGSw4Xmhe24d-FkzEKCMs5JG4PHbUGkh6XvVrhOmzBsCUuiIOOdn0zcPmcyXZWMerCrZlf03CJCWLfhBFhrm8AfBiL0lZsR1KdZf_3ZeX4UxZ4Cho7DKciTMkI61Z2jmUexQerTQumrJE9d5moJrZTe-0x3fmOjPgwaw7FFNCaTWlL2mwvzWKX1E0jIGw4lYAqSSBo2Af7XN3_dXs-XUXlH5QfDoEmQlaZlfUxw0-VtQfEHl0Ly9TboU-H0cax0zx_jmuW0ZJ2YY6tkfwbYUh6VSABoXU4Z2WkYH-_QGgBiGoB5PYsQKoB5TYsQKoB5XYsQKoB6a-G6gHltgbqAeqm7ECqAf_nrECqAffn7ECqAetvrECqAe_07EC2AcA0gguCIBhEAEyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDkBBIvf3BOljW9qHtw7KUA_oLAggBgAwBqg0CVVPqDRMI0Jii7cOylAMVtAe8AR1YXgekiA4J0BUBgBcBshcQGAwqCjkyNDY0NDU2NDRQAaoYFwnWeOkmBOUAQRIKOTI0NjQ0NTY0NBgB%26num%3D1%26sig%3DAOD64_3GMxe3Qtj0mHmlzoADEm3qsTZhEQ%26client%3Dca-pub-5823754184406795%26adurl%3D "Draper Here's What Local Experts Charge For Gutter Guards")![](https://tracenep.admaster.cc/ju/ic?tn=2ce2e6e33746b4224011d22068a89c02&trackingid=136adc063bd8db1d9c42eb15d3816265&acid=21238&data=xLTpGdYR2fjnXdDvKIsgg0S4q6bwtA1w_VF0vIIjqpG9OpXw-k6eyGX8TkQ5WJxU3PaFy6bqguysI2s6ujF-orauw-W0dtnrpHwV2kpCjpbBAKZJL4q-x6TbkMK_NWqvbjNQ58-Tg9yZ9VDp-MrzsRB67pueFC_brnC3jGiRXnfKrNch9rpe75bp9ydzN9tXLdSXvI9tPx1OAqsMKNlaeug9dz4YD7n-3WQ7v0e0dcpQLYOh6mMeAP93MR3CzTMnecKPpTcruPpioWZCXOgeZQNSvhr5E2WDcQUzAn0VibhuQcbLWF9kgH9XTDKS4DpzQnERc5PlPtyq7ghguB7T2FB1KPTpCZxGpbr0ooRIQFbjv2XAkEQJyROoDP2IMOSkeXeFvYStOcIqQ3M7kGRuz5rZZmZR36Mm0CCZ-RTemWPBmSn1EOoZUb3nct956Tsj2hxhHSH1wy_BTcyGftAHWPJalB2UIux-HPuWWRJfjWjx6EUH6Xlw89ZfdTc8MZrbzfRr9giELetJZuatcilLSJh85DBtl2_Q9-EyFUVWHNZJGJr1e1xnEap2fsAxxA2-TPEYDL8ttopnWPo9g4Xr4jKa9zXyB2ciy-I7GqZkawFZm8DT5GJ-KY_PKUhiPTiqFnTEcDFAYKfgm4Opp63wsNCkOuH24Q0r_JDeqpRxbaqAO5WUfNtRa9oZQd2uKhpUH8BhHdK_EXK9nqmLIax5OkWDsnmoEcGmpP7RdXjwBuNtv8kMbwrArKOP96_QU-tQn8TH1UdjRozjY7iUcU3EWEN8UT-xuTgDVGr4uvWS4IBg8_eMEjqADYX8YGwsq8hY31bkqad_-BTk-TJnUmARVsnJyb1y-GoW05_VImOM4L_aEXV1PYJ8iAg9Db4gnKMFWWIMnkhksqtF6OJcv5jYRNeXsDjcrcbnPLNFfBIkPYBWc8So6hHl_V4bfQ_qPhU8wgZNsqyTyYah5nHW6WW5ion3JJTs59CMCHC-nEkWqgkETUsaw5XjHqGFJXpfbQTfzgBi8Oksvv71HmipKw_uPCCoTHVV9o5rf9Sp4d1ARDz5ACQ_sPcHyrWVimv0A7Jib9ZYWzFa1fw6dkC0MDSx-wWqIjLnjTwYli3nbVMuHvq1_pYgvXaPvU8klIBhkAkNrY2OXhTCYBMo5PdyJ9wtmCdcHA2HGXRpFw1tvtkkIniRyqvGwzERMaYbtkxXm-xA0a9mFc4aHbFBR5_0wl5Y2Kmagjl6IKqWmT5f9MSBB9Z01rPayIxrzwLC1cH6Q79xUQ5lkSwZOtwaVAYu9yTgRXbUyeVBZehBBOCMu1oWpUEKF-V91Qb3vi4A1KLvUnNojNtvzkYcRc2GeqUTy8JyDt6oPDbnqTC4j-GNW673EpT0khwu9aYZOPH1G73k_UTYISkySHJmob8qPDk5fAq0cGCpO3kvn2O6iXDhpbo9H9fyOHMsObXsJbBIpZ21DsP1xBvps4xbnr3jAGd9WfcHhkCX2H3OpKWMWUAYz-GHzF2Gm6OKT9SbaVLM1BYvdWF_A-xYyBFm6fCfUvSDV-U88pOt4pAFDuoyTUIfj_UyYMmKSYhNvbz4mZs2mJyF_X-VNOfdfY-3qadYgVqObfveqzjXzDcRWjU6u1lX1UyhP3AhbuNSCJecul52KNw-RauD3T53OgFzFYhLwiIL3TB448Qrv6-oVArVU7VMcBn_0yBz09VwAzyD6ZFdqeOokUmTU3esxW6uQDGHWHeJ0fjPM6XeByggTMEjW06Al0fjdAVd98Ax9NQF1ijoMNwVFh4S_t10TWw3aspsfZcnWKRgBAHGnQIcwyDNsk3KeJj_zHs&uid=mid_ec00a4ecb4765eafdc0ae7b411bcfa5f&mguid=&ap=0.173993&tid=102&c_sync=1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTtMkRLZqpJLKu4nrqtU4olQXobmgwUL2on5ciiPFfLCZixFamNIUkYpm9xOFq6V3q6vVDHKypNT5-LyiGVK6693mbu6A)