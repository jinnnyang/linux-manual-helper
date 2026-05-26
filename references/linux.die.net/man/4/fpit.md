---
title: "fpit(4): Fujitsu Stylistic input driver - Linux man page"
source: "https://linux.die.net/man/4/fpit"
---

# fpit(4) - Linux man page

## Name

fpit - Fujitsu Stylistic input driver

## Synopsis

```
Section InputDevice  Identifier idevname  Driver fpit  Option Device
devpath  ...
EndSection
```

## Description

**fpit** is an Xorg input driver for Fujitsu Stylistic Tablet PCs.

The **fpit** driver functions as a pointer input device, and may be used as the X server's core pointer.

## Supported Hardware

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-BLKsLw-skozo7IGrPQm9osA82fZaHTvSaQlJws4OdoH9-kG48x4QBwS2n5q-ygvYWoWRxJX_gvN3BagedM-RPLtW-83kg2eM_WWwGCc9C4G9TgI4Y)[![Advertisement](https://s0.2mdn.net/simgad/3186243243671837807)](https://ad.doubleclick.net/pcs/click?xai=AKAOjssMv8DHv6EOFnWx-tUgbunBJXRq4IvFCgBPNtfLo2BnSbAdmhPJ5tuVbJ4owlXLMrsJUa1ifzgfAKpKyeIxSCfylyXUQRKtj6fAiIduw9nOL9sDz0-NPVqcV02lh1IbKBFP-tme8QvuXzku0T6yGZ7cH09UIsknLqix-SIV85BNOdpXe2ymoo9BwHQB3X2sOAs3wdqhjTnBP4D33Tv4TsuKMppTKf3kYItUcfDWf50_vLZtu5MryMlNiyFHfiEbO05qchjQQ9blHpAGXewKp8XFuFQ9ixntZSQyc6tJyuKXeCKM8ElYsEk5Ybq5M-awBkt6kTOhC3rR6HEn_JBSNh5ejQWNX3rnj_V2BzIHne8TcTkoEuByQ7PESewaC0gY-z2Za2sxYd_njYaBczZ5VarP5CdZOrIfvqBKiB_B98UF0DBS9d7nLIf4VYBx8ohlf_GUt0jPKaoJh0YDrLwn-sE212BA0PlykhbZtGPYhg9cLtNfFGGWjo2-1Fe1APMZW8vQ_fyrff19O8LqzopmMiDelRlZ2XslliV1AVTSLOGy1995T3GLkZbnvtKTnbfvbHa_IzBzy3Dw7IISVowUxSGPK2lqrUR9c0MQYEqtAaD4ozc6Ya0g2nvsIjzd0Nqoayt16qRrirz-PZvckK-dFQuZ6n_wtxwr-0nFKLJBtVVl7qwtpzoB__cXFoqJNjyb4SwIg0aUg4DfRh6eY1idbPvCfUT2JtKkpWT8IxlVUJcq1mMOCcNDOraW336LSXf-bLzlVvITEJZatMUp-CnnpXV6Bv9n7Jy3HC86rep1zw4aYTbjr7r9x5DPXKa9K2RlK9tni-ChuuL5Q2NTNxCo9-kfExXwr3GxxKJcbn9G9TQ0xo1ZXsttbTbzOpBANtazgIcrDc2mj_NPG0xjZJfoMkMqbi6yc0el7Qlxq0Uqre1iREmWRmecg9_LV3yCtV2v2k-XAmqjiSX2Uyzq-ctA7OIB91t9gjoR_7qYGcJADlyvS4Cb9Lj0DTA6TbzHe64UdRHuHNZ_o6M_-uWe0XqnSgwmTvtSPGBdUAd_mjdlZY5s2I2VDWV0RL0IQZ_rO6OR0BQjAxPE6D_6xtFrsn4osZEMVTXq65rMiLRmSjvbPUjSA1ReibNnmobFwV35Jfwapvkl6aC23Lywo36qxnyNqnqV32gTR6E61ql7ge6RHqsGn8oylRKhqwtPii5B1fq7aGIdLk-el5p7qkxNsDt5u5FxW0J9KSROTAAJGkz5VmbVgzxLcnu_f5QNb5CHAwWJlI9Yu2bfcAimVse0sG5B4fMms95HyLojCn5cqL6K20bUi-dmgoDBQ7beCmrQSzqJ31nkLcBev0K-QQw-eBwqqB75SiScAtPsYBijOLL1-V4oMDjhNeKdY-J4q6lz5KXWKJWvVpdDD975s2zN_CrM3LskbQKUea5nPeqlNI5HtyQ5jU9Uhy86OAbHA9XrOxQl5xCDBr_KbPVFaJAgkzgAU-QPd4LRcGJb7PZXAVxoVnDeRA6bYBe7W02UnCSASRlTSmXMM_espRTBz2XTGLggJNN-LjBdelfvZhBx01EvwbNsmUrPAI7b7qi-BMRPfESlKAXv2e95lo37O78OOSju5OD0tGx3ijja2DNPidcrVbyWjSbY_GQ8sZFBorJrIxe743C854lPpnaDQx7WSULWWoUjhPfGyQR7gpYBgEcyAV78MDTVaJw7iQ&sai=AMfl-YQ7Ap2VwsLXu9E7yT--xG-_CkNMKKzHGXEy7uRxdRz-w_X7chrd34x6vSlgqYIGo18ZSPgKpr95GhoE7XW_bXii-hUeidVf154Vt8F0haZ0xzYoQWiBrHPWCVN70VZM5AbRzvvUliIrZemXxIHt3p85oGViaDkucoeqC3a_kQC3Ys_ltZHPHZL4GNQKgNH-1ya6FXtyH8drvtZuO4Lc0Gec5jbrMCawqyu3_xQhf3xhdMswF_vF2JfirC09KsjHSzHKxcrlW4UZN0Buei7mvxLw0QTdrSx3qAIBnfgBGdINpM--EWNsRvk46gbfX7S8GhTD1ppANgtkIS8ZFKM592VY12dJ0ZKxwDJod8SZOz8hZY_qUdVeXQl_XWAYjgkqJc7lFvA6padgqpQZVOF7d6_eRMQX5CmtX_M9_L6pfurZHlkpu2zF4dasSkgtsPPefs2qp9SomN5EF1sKPb89vOiNpBx1EuDVwgcMfLhO7MSHuKVlnGPJEXDnbeh484VRSPTq4okVsrvsStNe5JcRW3LPYhwiiTBF1PBDOvUK5VsLmCe9s7ggIN5L7wwq1pu3wPJwUWHgeOyEnOzkpQ4Hn8I993j40OEVKrKrlIaEM4fyZK5U1I2AfwBSf9z_9dqDK6Mu1mCX351unLraGLpHTRbpc7D5uMcHA6dufa6BudqJfX8l8Q28UKsfYorMP_VmFAGOCnryuSQHrrRLhxSrDWQOd8fToQJOI06HrPPHh4SgNIA1mLPiyMWlp2XxhBE&sig=Cg0ArKJSzJGryU1NecFj&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9oZW5yLm5s&urlfix=1&adurl=https://henr.nl/van-ai-idee-naar-implementatie/%3Fdclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D23817214457)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWZV2sIsghhwAF6TYUAriq0kBP9n0bBBCJW2PGo9K2tFOcUS8GR4PFIUmOlAIkhmGtRYuk2-tw4cbIU2OAwbx_YfyJpBdQVGaFQKmgXOXJo5UScyafg2JXsfhJtTTMpZgNSzUvjYOqsie-WSpbu1WKp0xW7PrzWVqxJXFmfUHZ4YPtHWgAYkU6QqxVpCr3T5a4PguRKHiAkWez01jmrTDjxHkQeIRUPo9UiRAbHsT8PeimVMbpDjJKXh1EMf-KcFewQ0uZJIY3ViywD6un7DimT6NHoVt-SvhiPjycBHm4pGJ5lsiNnsYStos0qPXX7BWtI-HKgHA6B330JQh9KNZkXpoTijnuG4LrKEQh56GuLUiNiGqvPB39a5Eil5nc6-WS7IMA5D051IFUQ4og2nklFNYF9gkecWVVxYC28LKFY2iK9inLOnnW1PK87XR18XNo2memCU50EFMbWfzy7QnLOxqAaZnWjerkdxjCvlPkVxVErTSCISBsGTFyuoljY5FoYa45psR91Hpe4KbD4e-mCQZf422LXd7uFrCVWCvldFfglhaRS77vvQLrjJVnX_5VM44KYiArqgoZpQUUHvEg7Krzfv4LonH3E0iIrav3lp9H0awTJE5QQUnZAo3SVfBL39bLA0TGNR9DsbktLak0B2UVhtbHNhC4VIMFUXFMt0q-hOetcz_cZgamfIMIsQaJZVw9V0jGIayUQ6ovN-1gCjvAxBA7lAYiD9FxTT70u2qBA8hueprO4S0UoYVjMiNQTUuBDrMm4-xv1sdo2xOcCZqcnzD9883WjZI34g5EmwPkenVfZCP6FYHegWXmATp0TEWAJy0ZsIZrDA9x3Fi0Qi_syzZUneBeWaQimkH5XJ1y3gbvDjNVqf6FXuOSDTsq4pMkR7qTFemu0QDNu9orCykqFdaiN7o9KGxgQ04eGKebeEkrRsaDmyEWxUE8styjIxTszuGpVGPTqRDw2DMqe2MB9m0CDCHCoCmXH0RngzrkCrZ6DeB55r5Lnn9S3LuKAleFBSfw5D-N4QRKbj6bjL72V322B9lVUCUL6sYptkGaeJALtsRdUp3fdXkytXmzuSeEKByoys2swhmcGJOP-w6XeH1xqFlStmzGNla7RoD2l9uJAUm85ZSogukb5k8CkxBWdaPhcXC1hc7RC98BRvMQyZ_2syHwo8l3OdHqS4ZTGJ0uH10XbEOGh8PvSZcx7Jb2pyCg4RKl7CUHMkXvZ8u_ouHXo64YPEVvfm2L9da_KO8dZXBX3tt5gYTYatoiZfijKMNQIR6XsNARnBpKzaC1m9HRM6F49C8XEkF46fF8xXLzNDI2ob9WaMSZ4MzLnct7SBkQ75ve5W4MRO-rTP85PQH_31skSGOzz40hGWuqwFBVOlYwzmTUVNu15mq-8dS6Ifz9i-HGztzJXLCZPlBupKE2nX3G1XuOl6JBTVm6mJnMCPFhc0x8A709ExXah-UKh5wyY1lVybCeGQhZp0EpbjKBAFq0StkDOjCKYnxy5vj8Qqj9-0gkk218bGonhV6NW0cifk3SsFgXzREIv0s5XBdvZ_XMcA3BTOi4xNzhfAfF6D1xUHCh1kCEqQTzhGAoYnp4eRlYYz1-qrlUM5w9dz2Rsh65-MWyPT7M0xiNN9e5cgUguwfZ-PHT43iH2_XLW_6464r5vZKJ3VCF-I5IhCIU60XJCN6e_1O5ou-BgSSKLNnAudRNkO1ghVHlnCpEhj96MbY9ryikSLb7JPDYOSN_V_zPTfOT5fJeXtt6uS-T5QwoAYj7awwnXdlrUg_JBKqi16KUQPTq3MVlOT2qNt0ZO_lgFZpf8LszPXu2vR15SP5P8Y2ChnnG1z31yw8kIqUMl8ywabKAA3ZjhqS77D1cHxjpgdoZ7i7IT9Eotz-HX2Dmzw9Plp1PMU1hJJRU3Tgp48bbrxZE6yHZB1BLeVOTA56bsA6FKeKBLcrigOOJ3PTWSp3c4Ul8H6kAYcpnLd41cuNzH47qo7QAsRs98ZPVmoNE54mW_e4W_p78859nKD3CjbKriVk58JjGHX-CC-CERwkx3POImhLRy8e-_FK9e_5Ns-2fZI77cdvnfhjOHg7JB7lT7z0owYK4PTHHk-GoCHIEnj9-TggwuHGO51_h34BmZN_Td1fBwXNBlS4jVBkJHDIKs8FdTAWcCHSnzGuA10qkosxSe-ES45C3ezOuVs3RRiBke8TTisnDUGZFcWSTPmaeYP0xRdlwHVik9x883VhqGGhGaS-ycUIe3aNbpO2t7tVOBbL0f7luih57Whhpe3Z7Hkv0M-6V01GeTMDAwiPh29efCJXzRG8pdnefNdEAqIOfAMzEbRBLd2pYx908yr_l6XiXsg53yb0FLEIVeiKg)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTCQMOlUozjcovTcyqIaD0vBeDXxvyddB8_EaNXmbVOv4bjLJBJZPknfTxJoK8YgJf1l6EmbQR7l1rOgV_1Gekccw4aXA) This driver supports the touchscreen of the Stylistic LT and (with special options) of the Stylistic 500, 1000, 1200, 2300, and 3400. Modern FinePoint MP800 devices will also work with this driver.

Under Linux the Fujitsu's serial port is not, by default, detected. Therefore the port must be configured manually as described in the accompanying readme.txt file.

For example, add the following to your startup scripts for Stylistic xx00 devices:

**setserial /dev/ttyS3 autoconfig**
**setserial /dev/ttyS3 IRQ 15 baud_base 115200 port 0xfce8**

This driver now supports Stylistic 3400 (and possibly other passive-pen systems) with a special *"Passive"* paramter. Try this serial configuration for the 3400:

**setserial /dev/ttyS3 autoconfig**
**setserial /dev/ttyS3 uart 16450 irq 5 port 0xfd68**

## Configuration Details

Please refer to ***xorg.conf** (5x)* for general configuration details and for options that can be used with all input drivers. This section only covers configuration details specific to this driver.

The device supports the following options:

> **Option *"MaximumXPosition" "number"***
> : Sets the maximum X position, use this to calibrate your touchscreen's right hand edge.
> 
> **Option *"MinimumXPosition" "number"***
> : Sets the minimum X position, use this to calibrate your touchscreen's left hand edge.
> 
> **Option *"MaximumYPosition" "number"***
> **Option *"MinimumYPosition" "number"***
> : Same as for X axis, but for Y axis.
> 
> **Option *"InvertX"***
> **Option *"InvertY"***
> : Invert the specified axis.
> 
> **Option *"SwapXY"***
> : Swap the X and Y axis (after inversions).
> 
> **Option *"Rotate" "CW"***
> : **Option *"Rotate" "CWW"*** Manipulate the invert and swap options to match screen rotations. (Will behave strangely if combined with invert or swap options.) New users should consider the *"TrackRandR"* option instead.
> 
> **Option *"DeviceName" "name"***
> : **Option *"DeviceName" "name"*** sets the name of the X device.
> 
> **Option *"AlwaysCore" "on"***
> : enables the sharing of the core pointer. When this feature is enabled, the device will take control of the core pointer (and thus will emit core events) and at the same time will be able, when asked so, to report extended events. You can use the last available integer feedback to control this feature. When the value of the feedback is zero, the feature is disabled. The feature is enabled for any other value.
> 
> **Option *"DebugLevel" number***
> : sets the level of debugging info reported.
> 
> **Option *"BaudRate" "38400"* , *"19200"* (default) or *"9600"***
> : changes the serial link speed.
> 
> **Option *"Passive"***
> : decodes the passive pen. **Option *"TrackRandR"*** automatically keeps the cursor synchronized with the pen's position, even when the screen is resized or rotated. (Recommended for tablet PC's.)

Example, for Stylistic LT setup is:

```
Section InputDevice  Identifier mouse0  Driver fpit  Option Device   /dev/ttyS3
 # Option TrackRandREndSection
```

And for other Stylistic devices try:

```
Section InputDevice  Identifier mouse0  Driver fpit  Option Device   /dev/ttyS3
 Option BaudRate 19200  Option MaximumXPosition 6250  Option MaximumYPosition
4950  Option MinimumXPosition 130  Option MinimumYPosition 0  Option InvertY
 # Option TrackRandREndSection
```

For Stylistic 3400:

```
Section InputDevice  Identifier mouse0  Driver fpit  Option Device   /dev/ttyS3
 Option BaudRate 9600  Option MaximumXPosition 4070  Option MaximumYPosition
4020  Option MinimumXPosition 0  Option MinimumYPosition 0  Option Passive
 Option SendCoreEvents  # Option TrackRandREndSection
```

## See Also

***[xorg](https://linux.die.net/man/1/xorg)** (1)* , ***[xorg.conf](https://linux.die.net/man/5/xorg.conf)** (5)* , ***[xserver](https://linux.die.net/man/1/xserver)** (1)* , ***[x](https://linux.die.net/man/7/x)** (7)* .

## Authors

Original FPIT port: Rob Tsuk <[rob@tsuk.com](mailto:rob@tsuk.com)> and John Apfelbaum <[johnapf@linuxslate.com](mailto:johnapf@linuxslate.com)>

X4 Port: Richard Miller-Smith <[richard.miller-smith@philips.com](mailto:richard.miller-smith@philips.com)>, based on Elographics code from: Patrick

Lecoanet

X4.2 Cleanup: Alan Cox

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXfDohfpmajAAdP1S9CFAi6JA8lbm3X8fiPQq8FpGirn_J4AEITgYRK3ctvj4PV60YxAAo7eNY1AVA0j5JsgimXXQ_pEJ_iiYhwFR8llB-PKaFCB7O59YZ378x5aWADyNKO_a8RiufUYXJ6SahTsBw5SbxMS-pvgtyF_hiVw36RqK2KWK438-GYAovxdXDZX9yszkw67ufAOa2IYDe5Zd9VTmFsO0XpF5n_dFGaQtjLVUZHTqzMJxeMBzcNhkmAVbXPiHy6Gb_viqxcnDT8gUtGt_7R3dm5R8FntvG_J5f9PGQ3UAJBYCGe8ShURQsCiw02MtYly596huOWaPigk0xnCVzNXx3h_fyaeHTrXWWEjPcOqMrAVj4a94hoievyuDqKKXhzsjekpOAULCS9v6U6TGqjkqF8a3zsxTCYwNv1Fb2lZzPok_84CMVrLsskc1LdSxrG72UT9w4BmOfupyRmvQyLOUlkb15U9_DUHT5FVsIUOcVTUMwKlpfTkXYuJamF7iAc3o7vrqaO_kparSIfF8iy8H3YNyd31Oyl948gIuXWhjaYuxdiG1MRoET3550N1hwG0rjh_cFK4AmcB_LLwCU02p1Bk-5ePeTjsl_3aqoQWNkrmdfvYICxn2hhvZliecNFi943S_ZO-3y9uVy0zOz9c0ZSP38Ohifkn9pzuvtoadgkzJ4pjDLor2IF31bVGxY96dQCORzgd_s8OBFkHN_ADJFWfXH0gxHY7bdvtuTnNTb-eUv81SnQCXB9WAl3eKXuywJpT856TYx0NqYyUjstR18sxBgns_50sxE8UMi8vjDLP9lu2Kf9KhbcW_EnGf0qeUt3UXevUIB7IkA3C55knPWNkdrrGCVGDRueVHc94kyS-O6y0y79nxYvfDUb4vtCDDQOnz1fFg73PnDs-ixdsEpnbm4DwLWawPeXaVZ50MLuChL0c1fmiVO2wbAvVDo6bjD0HKiM7SrRk3qM80QhrcJi4sVX-6bplmkaZAPJV2quv8DBNaqhw6L1IeyGntlyuT3Z5mddb6vDeJlaeD_OC5u6IFuEF3qNRwt7-2488eFuSSaj7G1QkeqBfGbK7BHNPfoIXVQurQyumVvfiQhnSUT91gyFhA1OgdyF4ZiS5SWtriKW6vDD8M_oOl569IGJC9gEbuWNPojzypDcfp7JfqfRnuNttIUoj3hamfDEjcm1PYGyx06w1qGftcAipIUH-iJmSqvql4a7dJA3jbCu1N7Og7w4l9dUGTcF-pQv-m93UQtY4b4rhOiUBacwOIVUccTuJNI9OBwci0PB68QYQjR2bc1wBfniUCnYB1JyP-Vzi84YHuUjH6tiymx3rc4p0mjKjSuq2Jt5kR7Z1FYY9ZdKaGn4W5ouzZkTvWvOBpiFZN6WwFRtBGmBzKcR8yl13DOCNLo9D9srkScGpOdi7mET6CIIqKFpmHpMfyXCwhmqDyTar6-EXOKD-qtRQh7pLpplI-sshQ5U0V4rr7OPJw0Hh27SRXslhWsEq-eRPnAeZkhNkEAciwaufmVBKOWclKB-1cyH15NvTYfHRevivJqasaY3Dwn5krFf7xbEzOEZ9iRrLcfD_xszy59crQ0zaU_U6-t9aNJxcH52E-pBnMXOu4m_VTomUMNR9jacv5ZrRVR1y3n33g-WaH_c1WN4gTLLRI4IWBERhZ_AMIR-HLY82oefobuySqii_vulkAh43UYKZEyVfCQjtZSlz4ivhycsplU0O0eCeVrPBITLV_HOPnzDeTK6pa7beQENe21JEibaU3iHyQJdw5qmAmeMiEoy_ajW5G5OtDpWr99fK8D98uHDg9KroR1rim9sx26WJnk4YJ8J2UElDxhDv1sjuA3dp9k8XdorY1ddBomWS0Ypi6mvpV8Hv7b1dsr1-aJVk0PQrVWBrP9lSXCkfQGtC-XUALdfdwuVx7EgoR3Kxp-uniDuN_xygrm7tfmpPGAJKWqMvoVryLwl44sfM6z0qSkobvhEAKgIRMq5hW-yv-r8hynklxGhfsda7lcL5SSq5ZdDwGRPO1wzmmsQ7q47xoVGFWzz37QLzslk-K-IRgeyPDv4KCimQJnn_RGak9vNlimPl55YoMqGOCjoZyvlM5mW3xCiPYWvgog2d0H3fxUaNieq8KVOrGLXC1h97OKatJ84BvJpK8FHYOrQa3eHssYP3R2QZAFVIMzgdEnNDcwh-U4AKEmrWWkQj9B-OcSZ7Rw0hgyulo_fs6JVojwKsIAHV-7YvS9JzVUjXsESew9qWDY46wwXXlWOAKxZ-jRHZhUAtL3DDq4IUHqRf5nAMyvPYK3_qXhPZgoZ53Whe49k0e06bA2S1br_TP5bxVW5TdhNSs7CUE83Isjjws0ErVvpNtwohobMn2Dc1_s-NfbUeY2KmBGiCuCBAB61J8jkXrzZ_UBpbActgvj6n9RwCWGrAN9YgX2DSiGHcDGZOQatmgF3AglJPegjKGhyNgmwVoHuplyYZI-5mGXsfw2dZMkIikrZzgFBvjl0QCYRFBsCQAy_f-Mnk8tx0IKDePWMK-pHG4sPrPQXzNibHUrIdqPa-Lqp&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQJ7Ok2xXe_ICH5ZssfcFfYm3MUDwucBfoPOsswvGHaCRgqtYAW4RBOfZDbq0mrOKxvKY53zjsq2jDvc2P6UVNe40hleg)