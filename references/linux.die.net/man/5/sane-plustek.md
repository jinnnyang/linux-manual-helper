---
title: sane-plustek(5) - Linux man page
source: "https://linux.die.net/man/5/sane-plustek"
---

# sane-plustek(5) - Linux man page

## Name

sane-plustek - SANE backend for LM983[1/2/3] based USB flatbed scanners

## Description

The **sane-plustek** library implements a SANE (Scanner Access Now Easy) backend that provides access to USB flatbed scanners based on National Semiconductor Merlin chipsets (LM9831, 9832 and 9833). If you're looking for parallel-port support for Plustek scanner please refer to the **sane-plustek_pp** backend.

## Supported Devices

The Backend is able to support USB scanner based on the National Semiconductor chipsets LM9831, LM9832 and LM9833. The following tables show various devices which are currently reported to work. If your Plustek scanner has another Product ID, then the device is **NOT** supported by this backend.

Vendor Plustek - ID: 0x07B3

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
OpticPro U12       LM9831  600x1200dpi 42bit 512Kb 0x0010
OpticPro UT12      LM9831  600x1200dpi 42bit 512Kb 0x0013
OpticPro UT12      LM9832  600x1200dpi 42bit 512Kb 0x0017
OpticPro UT16      LM9832  600x1200dpi 42bit 512Kb 0x0017
OpticPro U24       LM9831 1200x2400dpi 42bit   2Mb 0x0011
OpticPro U24       LM9832 1200x2400dpi 42bit   2Mb 0x0015
OpticPro UT24      LM9832 1200x2400dpi 42bit   2Mb 0x0017
```

Vendor KYE/Genius - ID: 0x0458

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Colorpage HR6 V2   LM9832  600x1200dpi 42bit 512Kb 0x2007
Colorpage HR6 V2   LM9832  600x1200dpi 42bit 512Kb 0x2008
Colorpage HR6A     LM9832  600x1200dpi 42bit 512Kb 0x2009
Colorpage HR7      LM9832  600x1200dpi 42bit 512Kb 0x2013
Colorpage HR7LE    LM9832  600x1200dpi 42bit 512Kb 0x2015
Colorpage HR6X     LM9832  600x1200dpi 42bit 512Kb 0x2016
```

Vendor Hewlett-Packard - ID: 0x03F0

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
ScanJet 2100C      LM9831  600x1200dpi 42bit 512Kb 0x0505
ScanJet 2200C      LM9832  600x1200dpi 42bit 512Kb 0x0605
```

Vendor Mustek - ID: 0x0400

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
BearPaw 1200       LM9831  600x1200dpi 42bit 512Kb 0x1000
BearPaw 1200       LM9832  600x1200dpi 42bit 512Kb 0x1001*
BearPaw 2400       LM9832 1200x2400dpi 42bit   2Mb 0x1001
```

* see also description for model override switch below!

Vendor UMAX - ID: 0x1606

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
UMAX 3400          LM9832  600x1200dpi 42bit 512Kb 0x0050
UMAX 3400/3450     LM9832  600x1200dpi 42bit 512Kb 0x0060
UMAX 5400          LM9832 1200x2400dpi 42bit 512Kb 0x0160
```

Vendor COMPAQ - ID: 0x049F

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
S4-100             LM9832  600x1200dpi 42bit 512Kb 0x001A
```

Vendor Epson - ID: 0x04B8

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Perfection 1250    LM9832 1200x2400dpi 42bit 512Kb 0x010F
Perfection 1260    LM9832 1200x2400dpi 42bit 512Kb 0x011D
```

Vendor CANON - ID: 0x04A9

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
CanoScan N650/656U LM9832  600x1200dpi 42bit 512Kb 0x2206
CanoScan N1220U    LM9832 1200x2400dpi 42bit 512Kb 0x2207
CanoScan D660U     LM9832  600x1200dpi 42bit 512Kb 0x2208
CanoScan N670/676U LM9833  600x1200dpi 48bit 512Kb 0x220D
CanoScan N1240U    LM9833 1200x2400dpi 48bit 512Kb 0x220E
CanoScan LIDE20    LM9833  600x1200dpi 48bit 512Kb 0x220D
CanoScan LIDE25    LM9833 1200x2400dpi 48bit 512Kb 0x2220
CanoScan LIDE30    LM9833 1200x2400dpi 48bit 512Kb 0x220E
```

Vendor Syscan - ID: 0x0A82

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Travelscan 662     LM9833  600x1200dpi 48bit 512Kb 0x6620
Travelscan 464     LM9833  600x1200dpi 48bit 512Kb 0x4600
```

Vendor Portable Peripheral Co., Ltd. - ID: 0x0A53

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Q-Scan USB001      LM9832   300x600dpi 42bit 512Kb 0x1000
```

Vendor Visioneer - ID: 0x04A7

```
----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Strobe XP100       LM9833  600x1200dpi 48bit 512Kb 0x0427
```

## Other Plustek Scanners

For parallelport device support see the **plustek_pp** backend.  
The SCSI scanner OpticPro 19200S is a rebadged Artec AM12S scanner and is supported by the **Artec** backend.  
Only the National Semiconductor LM983[1/2/] based devices of Plustek are supported by this backend. Older versions of the U12, the UT12, the U1212 and U1248 (GrandTech chipset) are not supported.

```
Model             Chipset    backend
------------------------------------
U1248             GrandTech  gt68xx
UT16B             GrandTech  gt68xx
OpticSlim 1200    GrandTech  gt68xx
OpticSlim 2400    GrandTech  gt68xx
U12                P98003     u12
UT12               P98003     u12
1212U              P98003     u12
```

For a more complete and up to date list see: **[http://www.sane-project.org/sane-supported-devices.html](http://www.sane-project.org/sane-supported-devices.html)**

## Configuration

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener="">![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-AYFRDGDfinHW9AcLjOOLN9q0tciDw_wVQMUZTnWxKoWbMZtPzWs-St1x6aRtyNkseZGEg2fTagvp54_fxKmWNtXH_zaW0NEqy8HCYk7ci_J18T0s0)[![Advertisement](https://s0.2mdn.net/simgad/6492130996153379159)](https://ad.doubleclick.net/pcs/click?xai=AKAOjsvB7D3DMtdwA9K74fNitscc57nQCAPuzBZ2md4zhclBgz2qyJuPmfy1qSpWYW0kMoj7tehWM9kkopWqH_z6lJD1V6FvVq9p1girNqmZSvgYMV5FWsFMGNUFsKYxG9dTMSCDuXw2cNxzZ94xVP9n0Lwg_7328WuwVoAMvma8tmKhjBDQ_cJe4NGui9Hiww9L7rS0lhYyxPQd9QZ0rWMis99M3lcKvLVJZlO99xCT32TM0a8vEIvpQoZvD4nbMq5hDXEuQBgpcI_Pay3rO8MPTEKFxvRx0q7pQo66VfGS4FtpQcAmRecoUDtfRIn7QFSg3XjAK9njZc3O6Nw8lYvIkt_anVXUDMe5lHlIU9CXqEIMw9tNJU0zGbi8rFQNFyZl8yg8W3pbcsK0EK_LD-C9EnaIlT_INPjxJqdlpUg1GZHv6ew5Zoddm0rPEGyiBBLjc-kLoccT-5QpbS9aUxUayGvrmrZEEhMCipIfBBkutzJwR0iHhvWYDbWdvDVBdRSUbJqBEbSdS_vA0VECbq1TPfmf8yeFzrHScY2dftji1tn5EGoi7DYTYYZHzQ4hZ3VDJQbXDrv8Q9X0ws_yi41huWWhRAenCvRaj734c_3hH9d493DdaVl3uOdLrrJxkAjiwyTYvGwxrI4gNi-LtZtpgUiRiu6EhjU2AUwPVGb-jvmEKIrnBmknjR-rkpgpyzoDtPAHjaLpsKeQMxVhBbHtqHCRlt-xQa0oKzDw4GVJt1hvMylXifGsDzR4NHwHE152Ui52QTPLyuShmXIIVj9pjKG4mOfGVmqt-NQro9bSATKDxFdoxlp_oE-5LfG9zDrHIus2Zq-mynVmwHVctiBQtV9KEacK65Gb_NvjD9fpXLm2nrQ9twm0XtrjjWFjZNBFSpxkV30gqDjhJ-T1vN60zDqSLhcAmLPga7nz0deagBtOGtbRbUrWbWdlFcMXZN5CgxGACrJWL-jR9HHi8T7qO-spBSqvYudC5cR-Zj2EUxettRSWEUAiTCPqqhWVOnLeL-p8FBspOlCPui-Yi8GIufJvwtKvdX4cETPlpzE_l9Fw-gHBk1ejXP29uFKDCRtsqAdfJ9-_1xie_D9mCwR8FnXjTHxzrhQIxDqMhAcuCKVRReywzTbd-QXovXo4DNwCpcXtmQIrqHywIC4laDY7aEHrIXOp83sWjOl8vRKXAquUFvn6JcO49iSDLbP1DL6bI9Z06RBp_ztpfwCN3irjaAd9inrn3_fIktSERDTVh16OD-DL8CUlmznODgyyFziLhxc61U0wcWYexG0LQCZA7ZhsrFsu8oYceas0AXcRZ7CqUv0I4GLv8Iyv-SnRx_laXu2c4zBKsN6md_7anXL5PqDXdBbJ755mS3shZDx3gn0-ebkb5taciOSzk6EzaRpfZCKoUYD_dxW1AVdKuTGt0M6TRfcSC5FcpPo-H9IS3hwLfl6OQ3Myulfqw5yesnimkWDaYHWTSmiJ9RgkBb2OpsqZKc9N1lmuipbkdQTR4vfW_UT69h5FtlPEjxcEneIqmyPutil04FTz6vhp2FInrOBhFoMdNYUJ4rwKlw_7JAmLnayleaRnEKToeCnLMNn7fVDfdIKcHy2LPyJ4Ym61TKTSjNdrGcFA4vH7H5Lun7QT2Rov8B3jBeymZGE5QSd285DFUfpwtNlEsh4CSvRqU6oYHAUP1EzaSj0n4mdxV1CzkR0LltcdhDP1wGwtFpzEZMqdflybojvcoIbxvzDqMyi2oVATWGILw99GzPVhgbfgI6L3bjADBoG85KG49FnSg2OZ2UkrYvEDEZwWJJQ3H2wdrO5AEasdjhfGhMnvoo6UJeHgt2j2hguPWjsZXCFgJxRv14O6mxs5WHXpnhQDlmmS_N4rem6PfTXUJss-DMo&sai=AMfl-YR4aF1YG1HjaXBL1gwwJtITTM8kNi1g0CWtw8M5qKttArG6VAKRwMPUkcVI4QQYnJ8pg1i8QydEAhcnPueMPTOodKLdidbchd-w3Us-YRbqdS6kJ-4ls2mdPqcGGHh3Eh8A4zz-vEy9nbmXUXqc-tBxNIPVk5AIL_QxUzjyCIxJLOQM57Ql-ogctyKNl7tcVCL2zCFZYIbJK1WtSWU3qmWBORuzPkamGN_XzUiPUO8jK_Fr9YcOPCxoQ_f1rDT7Cy1rEtg46EaZGCaBX4E1YefbuYWPiuf97o81r6ZjtMwOwUkYlz-enhWhVmdkEGq0OmZGtU8-_pRK-_OOrtWTlBeldRWVoO_D6mksKK4P3_Oetkk66imN9sPQDAxyD-2CX5kSeOwuIPmjtFAoQGGk2ofrqzOI0f6sVdDuWJ5NvaL1bl_I1IudFhRDHkW8B-uBmFBVUj9XijWa-hmFrj9DLvRqe7K8-Sn5-i1mCd99BrlbkZyDABXaORkEW_Xd4Q4nDHvlmN8799lkZWFBAPJt0ViWhJIXcVErZmnTqYMQ0ZwCrAaryKOGNBaLKTGTgHZpCTFlWHmzjNozu689Yx8z2pHCYQUdCw6fVK2l9ANuuIDCxTJL7DD46No70S-HK6m3CZEb4B9XAVolWRu4ge-OtFQtj8XRyQY9fkWallakW8oyeYnrVn9ECDvs6N73Pz000QRdahBeWNqmRjXmnKNwOnjoZmdneMasx7B9YVD53qcY88wQaSKqVeSsDqXCdq14-NI&sig=Cg0ArKJSzHzlkkEiInQO&fbs_aeid=%5Bgw_fbsaeid%5D&crd=aHR0cHM6Ly9zaWdtYWFsZHJpY2guY24&urlfix=1&adurl=https://www.sigmaaldrich.cn/CN/zh/products/cell-culture-and-analysis/cell-culture-supplements-and-reagents/fbs%3Futm_source%3Ddbm%26utm_medium%3Dcpm%26utm_campaign%3Dmrk_lsb_2026_cn_cell%2Bculture%2Bessentials%2Bfull%2Bfunnel_paidmedia_ecommerce_TID000006218%26dclid%3D%25edclid!%26gad_source%3D7%26gad_campaignid%3D22727399497)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXN2YVjdBgUZNhm5MG8UKAQphJvcpKBoVNfdxKZAwlvhmg6kJpsympES3gD2JYHf5kjoroJkKqeeMUCHvZmsSYbIV_--H4_QaNo-EezCMuYvjk-WHSCPejM5O8WYVT-En_jgkUH_TlY8pMWNVAE8p1jBrqrb3_ISGsdUAT6SVPEILBpRtTcM1xwI64V8uTNc_koMgVbmNySZZXAl5RjPpWn_mYNh1owGRqtk0wZ6VuUyqj4IgibvhPQrZV82XtReG1iLv6ctsjLnV-cCCo421LYIb9o_ReNLtmlLgR5xZ832UD96gXJxVsj8S4CU6qOmCkFwokSrPFVjS8X7D7JGuf6OXsyiK5jp0NpkpuqOD7PFUdFdj7U9Fglhv251HF1W3u8VLjL5qOBGHEodgxk4jBZfYUV0bf85yghVByvdTaPEsrymVQRxANVHgXSUOW-aDmmby-MQgAkKkYXJuRSfXFtBJNgnyhfc07JC9RyPsUjkwLlYf7bLhgICWx59Q1D5W80iqzhl7CvCx8vO_8Sj93KvDLqzU2u4DlA4Xnkv8GiK6IrerlAn3meeHtw5Xj60rVlAiIgtJdA8i1ojRh0mI6TzA6ByIdetblBDLZ2udgRpjo7e6_-VCInyKfli94AeCmXuRANZiYlwg2sBCl0bXdulyZWJCif_U4dEiWAX_AtlbFZ1ox55PJma3-yOvxo1reoGTSXNGtzaynCznqWanwUEmhoyl9TFzlbLZtrZpDE8bH4MEc6YO9QUdrvuXfW2J3HGG9M13BmPfVz3Sa1aFIB8G2TJVvwG2EdKWr9ZA_2LR9Qkp_8tpHKKx-RsGbOLd9oQrXCibyVYoDLOEkRMkAxjHk52FZRioaGttjB1Je91dTfkUY0-EMY3lMb1VrZRJCm0vA6t5urRZucGfNbP_emlmzL-91R01z0GoC0hkoOsQPiqPws68O_f3La6FPy8YnmLV_HnYR1SRb34-lwbENhdIyVxLL5zvsiftMk1ZDExoqorexh-MPoRHubsIU99fj9o-ZNsnf9048pGOOWCUmTwInrqdjPDH6MzzDUZH5W6k3KC5ZT4hIud6hBts9JWJ5hLh-sRkNPKgQwKNMDVwzNh0MUg7vtpCpKomDYmVWmiblQG2JlWqHmSeZMfTEMW-ykqm-FOSgbev1MXKsa4wwPRx2BE_m2CtE5GuEOc7BQOnqc6GAeXbFKHC6udaeAMDvygxDkc-MmgMDJpp-wplSMfIE2J17SlaHB-eTFRhisyYv5V_kWgq45mTaDdjUJc62TkhgJS5NboIzFOMJgqgoWSNU69UhthtwiHz4CYH-h8PncFf87yCgxGArgsYVRD7pSQ4khWqcbXXZt8XwofG_ke_ePksU5yKB96Wf3tlE2TeDUHIzGAD5BkgEQvziAhC3dgey_2fdVLDtxoik8-Z1Dxt9W_XMt4MBTrUgYQIOsuBLOLWgM1ESndaysV76iEwDcVI_9RkaiASUOMYJ77566SJipB_Mhhh2K0yv0-A5ftDkX3kMFV93Hy20xIp3MBzzfDgBDeIUfRtuMsxM7yYhvCj-X8Cv7v2v4aIrTItGr_dSqoZ-_ubAuqG8h-qGJpEQAeDijIZo12gvUDXgihM2BcWJ-p6sQDKB1iI7htE98UQ-aLdmSNuVQkvCQaVwXvRLnF4VQH4rQ5DXcGRpvAnyUU1wewHJ1zvhCL8_RIrxGnoAguJqY_2rbkWIhQP-XA21c_GMzDqNwt31hYt4cUWTjgjV6xkWiXb9lCrwZYAwdSoTU89jLaGTZVAF-pvvSskwM0x85-LyAMizuMMBNtxIIzODU1j7OYFnjX_WP3fXyRKYifZcolRV9WClupnehBp1MTZcTllkiRf4i24mfH0ui_ktk0he2SkajgXNbSWRe0Dha0Kq9E6qBCD5Ay6eiMlLUSHShphBhq8B-UWjvi77mus8HF9i5tpX2FTf5WJecyD6yyfo66i3qW2QLOjqrZmDROuBBCBlMDkCKOPE0FpSdsLoZyfr2nfh262fLDheybP3dJ_7liXlqIPQxbqcSYb7ZsWbg0Z2XiNOVqBSNVK7zOZcIk4MGLludlDFZJUCuJUNEHToXun5_NGdDS3--teXrzU3_blaOSwrHTEJk0gIhsHb6S6G4QxZnDlcZuBoLtkjiEw2BIvxSOiV8XTr5t9qV7IySBhDCnmOx5NrTJWa3XEdvzvCV5F6ukLTSczxX8jkHfCuY5L_u5ZD7aZTRrGwVQh2nuVAZ3OSCGK3Huvujsuuu)

To use your scanner with this backend, you need at least two entries in the configuration file */etc/sane.d/plustek.conf*

: *[usb] vendor-id product-id  
  device /dev/usbscanner*

*[usb]* tells the backend, that the following devicename (here */dev/usbscanner* ) has to be interpreted as USB scanner device. If vendor- and product-id has not been specified, the backend tries to detect this by its own. If device is set to *auto* then the next matching device is used.  
The following options can be used for a default setup of your device. Most of them are also available through the frontend.

**The Options:**

option warmup t
: *t* specifies the warmup period in seconds, if set to -1, the automatic warmup function will be used

option lampOff t
: *t* is the time in seconds for switching off the lamps in standby mode

option lOffonEnd b
: *b* specifies the behaviour when closing the backend, 1 --> switch lamps off, 0 --> do not change lamp status

option mov m
: 
  *m* is the model override switch. It works only with Mustek BearPaw devices.
  
  ```
  m/PID |    0x1000    |    0x1001
  ------+--------------+--------------
    0   | BearPaw 1200 | BearPaw 2400
    1   |  no function | BearPaw 1200
  ```

option invertNegatives b
: *b* 0 --> do not invert the picture during negativ scans,  
  1 --> invert picture

option cacheCalData b
: *b* 0 --> do not save calibration results,  
  1 --> save results of calibration in ~/.sane/ directory

option altCalibration b
: *b* 0 --> use standard calibration routines,  
  1 --> use alternate calibration (only non Plustek devices, standard for CIS devices)

option skipFine b
: *b* 0 --> perform fine calibration,  
  1 --> skip fine calibration (only non Plustek devices)

option skipFineWhite b
: *b* 0 --> perform white fine calibration,  
  1 --> skip white fine calibration (only non Plustek devices)

option skipDarkStrip b
: *b* 0 --> perform dark calibration, with enabled lamp using the dark calibration strip of the scanner. If the scanner does not have such a strip, the alternative way is to switch off the lamp during this step.  
  1 --> always switch off the lamp for dark calibration, even a black strip is available

option skipCalibration b
: *b* 0 --> perform calibration,  
  1 --> skip calibration (only non Plustek devices)

option enableTPA b
: *b* 0 --> default behaviour, specified by the internal tables,  
  1 --> override internal tables and allow TPA mode (EPSON/UMAX only)

option posOffX x  
option posOffY y  
option tpaOffX x  
option tpaOffY y  
option negOffX x  
option negOffY y
: *x y* By using this settings, the user can adjust the given image positions. **Please note, that there's no internal range checking for this feature.**

option posShadingY p  
option tpaShadingY p  
option negShadingY p
: *p* overrides the internal shading position. The values are in steps. **Please note, that there's no internal range checking for this feature.**

option redGamma r  
option greenGamma g  
option blueGamma b  
option grayGamma gr
: *r g b gr*

By using these values, the internal linear gamma table (r,g,b,gr = 1.0) can be adjusted.

option red_gain r  
option red_offset ro  
option green_gain g  
option green_offset go  
option blue_gain b  
option blue_offset bo
: *r g b ro go bo* These values can be used to set the gain and offset values of the AFE for each channel. The range is between 0 and 63. -1 means autocalibration.

See the plustek.conf file for examples.

**Note:**  
You have to make sure, that the USB subsystem is loaded correctly and you have access to the device-node. For more details see **sane-usb (5)** manpage. You might use **sane-find-scanner** to check that you have access to your device.

**Note:**  
If there's no configuration file, the backend defaults to **device auto**

## Files

*/etc/sane.d/plustek.conf*

: The backend configuration file

*/usr/lib64/sane/libsane-plustek.a*
: The static library implementing this backend.

*/usr/lib64/sane/libsane-plustek.so*
: The shared library implementing this backend (present on systems that support dynamic loading).

## Environment

**SANE_CONFIG_DIR**

: This environment variable specifies the list of directories that may contain the configuration file. Under UNIX, the directories are separated by a colon (':'), under OS/2, they are separated by a semi-colon (';'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (".") and then in /etc/sane.d. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting **SANE_CONFIG_DIR** to "/tmp/config:" would result in directories "tmp/config", ".", and "/etc/sane.d" being searched (in this order).

**SANE_DEBUG_PLUSTEK**
: 
  If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.
  
  Example: export SANE_DEBUG_PLUSTEK=10

## See Also

**[sane](https://linux.die.net/man/7/sane)** (7), **[sane-usb](https://linux.die.net/man/5/sane-usb)** (5), **[sane-u12](https://linux.die.net/man/5/sane-u12)** (5), **[sane-gt68xx](https://linux.die.net/man/5/sane-gt68xx)** (5), *  
/usr/share/doc/sane-backends-1.0.21/plustek/Plustek-USB.changes  
[http://www.gjaeger.de/scanner/plustek/](http://www.gjaeger.de/scanner/plustek/)*

## Contact And Bug-reports

Please send any information and bug-reports to: **  
SANE Mailing List**

Additional info and hints can be obtained from our  
Mailing-List archive at: **  
[http://www.sane-project.org/mailing-lists.html](http://www.sane-project.org/mailing-lists.html)**

or directly from the projects' homepage at: **  
[http://www.gjaeger.de/scanner/plustek/](http://www.gjaeger.de/scanner/plustek/)**

To obtain debug messages from the backend, please set the environment-variable *SANE_DEBUG_PLUSTEK* before calling your favorite scan-frontend (i.e. xscanimage). **  
i.e.: export SANE_DEBUG_PLUSTEK=20 ; xscanimage**

The value controls the verbosity of the backend. Please note, that values greater than 24 force the backend to output raw data files, which could be rather large. The ending of these files is ".raw". For problem reports it should be enough the set the verbosity to 13.

## KNOWN BUGS & RESTRICTIONS

* The driver does not support these manic scalings up to 16 times the physical resolution. The only scaling is done on resolutions between the physical resolution of the CCD-/CIS-sensor and the stepper motor i.e. you have a 600x1200 dpi scanner and you are scanning using 800dpi, so scaling is necessary, because the sensor only delivers 600dpi but the motor is capable to perform 1200dpi steps.

* Plusteks' model policy is somewhat inconsistent. They sell technically different devices under the same product name. Therefore it is possible that some devices like the UT12 or U12 won't work - please check the model list above and compare the product-id to the one your device has.

* Negative/Slide scanning quality is poor.

## Referenced By

**[sane-ma1509](https://linux.die.net/man/5/sane-ma1509)** (5), **[sane-mustek](https://linux.die.net/man/5/sane-mustek)** (5), **[sane-mustek_usb](https://linux.die.net/man/5/sane-mustek_usb)** (5), **[sane-mustek_usb2](https://linux.die.net/man/5/sane-mustek_usb2)** (5)