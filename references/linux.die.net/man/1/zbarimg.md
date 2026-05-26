---
title: zbarimg(1) - Linux man page
source: "https://linux.die.net/man/1/zbarimg"
---

# zbarimg(1) - Linux man page

## Name

zbarimg - scan and decode bar codes from image **file** (s)

## Synopsis

**zbarimg** [ **-qv** ] [ **--quiet** ] [ **--verbose[=** *n* ]]

: { **-dD** | **--display** | **--nodisplay** | **--xml** | **--noxml** | **-S[** *symbology* .] *config* **[=** *value* ] | **--set [** *symbology* .] *config* **[=** *value* ] | *image* ...}

**zbarimg** { **-h** | **--help** | **--version** }

## Description

For each specified *image* file **zbarimg** scans the image for bar codes and prints any decoded data to stdout. Images may optionally be displayed to the screen.

The underlying library currently supports EAN-13 (including UPC and ISBN subsets), EAN-8, DataBar, DataBar Expanded, Code 128, Code 93, Code 39, Interleaved 2 of 5 and QR Code symbologies. The specific type of each detected symbol is printed with the decoded data.

Note that " *image* " in this context refers to any format supported by ImageMagick, including many vector formats such as PDF and PostScript. Keep in mind that vector formats are rasterized before scanning; manually rasterize vector images before scanning to avoid unintentionally corrupting embedded barcode bitmaps.

## Options

This program follows the usual GNU command line syntax. Single letter options may be bundled, long options start with two dashes ('-').

**-h** , **--help**

: Print a short help message describing command line options to standard output and exit

**--version**
: Print program version information to standard output and exit

**-v** , **--verbose[=** *n* ]
: Increase debug output level. Multiple **-v** options create more spew. Alternatively specify *n* to set the debug level directly

**-S[** *symbology* .] *config* **[=** *value* ], **--set [** *symbology* .] *config* **[=** *value* ]
: 
  Set decoder configuration option *config* for *symbology* to *value* . *value* defaults to 1 if omitted. *symbology* is one of **ean13** , **ean8** , **upca** , **upce** , **isbn13** , **isbn10** , **i25** , **code39** , **code93** , **code128** , **qrcode** or the special value ***** . If *symbology* is omitted or ***** , the *config* will be set for all applicable symbologies. These are the currently recognized *config* s. Prefix a config with "no-" to negate it. Not all configs are appropriate for every symbology.
  
  **enable**
: Control decoding/reporting of a symbology. For symbologies which are just subsets of **ean13** ( **upca** , **upce** , **isbn13** , **isbn10** ), this config controls whether the subsets are detected and reported as such. These special cases are disabled by default, all other symbologies default to enabled
: **disable**
: Antonym for **enable**
: **emit-check**
: Control whether check digits are included in the decoded output. Enabled by default. This config does not apply for **code128** , which never returns the check digit. It also not apply for cases where the check digit is disabled (see **add-check** ). Check digits are currently not implemented for **i25** or **code39**
: **add-check**
: Enable decode and verification of a check digit for symbologies where it is optional: this will include **code39** and **i25** , neither of which implements the check digit yet
: **ascii**
: Enable escape sequences that encode the full ASCII character set. This would apply to **code39** , except that it's not implemented either...
: **position**
: Enable collection of symbol position information. Enabled by default. Currently, the position information is unusable, so you can save a few cycles by disabling this.
: **min-length=** *n* , **max-length=** *n*
: Bound the number of decoded characters in a valid symbol. If a decode result is outside the configured min/max range (inclusive), it will not be reported. Set to 0 to disable the corresponding check. This setting applies to variable-length symbologies: **i25** , **code39** , **code128** and **pdf417** . **min-length** defaults to 6 for **i25** and 1 for **code39** (per Code 39 autodiscrimination recommendation); all others default to 0
: **x-density=** *n* , **y-density=** *n*
: Adjust the density of the scanner passes. Lower values scan more of the image at the cost of decreased performance. Setting to 0 disables scanning along that axis. Defaults are both 1.

**-q** , **--quiet**
: Quiet operation; only output decoded symbol data. specifically this disables the statistics line printed (to stderr) before exiting, as well as the warning message printed (also to stderr) when no barcodes are found in an image

**-d** , **--display** , **-D** , **--nodisplay**
: Enable/disable display of subsequent *image* files, until next **--display** or **--nodisplay** is encountered. This option may appear multiple times to enable display of specific images. Image display is disabled by default

**--xml** , **--noxml**
: Enable/disable result output using an XML format. This format wraps the raw data from the symbol with information about the scan (such as page indices) in an easy to parse format. The latest schema is available from **[http://zbar.sourceforge.net/2008/barcode.xsd](http://zbar.sourceforge.net/2008/barcode.xsd)** .

**--raw**
: Enable raw symbol data output. This format prints symbol data separated by newlines without the additional symbology type information that is printed by default

## Examples

Scan a PNG image of a UPC bar code symbol and pass resulting data to a script that searches for the code in a database and does something useful with it:

: 
  ```
  zbarimg  product.png |  upcrpc.py
  ```

The **upcrpc.py** example script included in the examples/ subdirectory of the distribution will make an XMLRPC call to a popular internet UPC database and print the product description if found.

Scan a JPEG image containing several barcodes and display the image in a window, also disabling recognition of Interleaved 2 of 5 codes to prevent confusion with other symbologies or background noise:
: 
  ```
  zbarimg --display -Si25.disable  label.jpg
  ```

Look in a scanned document only for Code 39, using XML output format so the page numbers are available. To enable only Code 39, first all symbologies are disabled, then Code 39 is re-enabled:
: 
  ```
  zbarimg --xml -Sdisable -Scode39.enable  scan.tiff
  ```

## Exit Status

**zbarimg** returns an exit code to indicate the status of the program execution. Current exit codes are:

0

: Barcodes successfully detected in all images. Warnings may have been generated, but no errors.

1
: An error occurred while processing some **image** (s). This includes bad arguments, I/O errors and image handling errors from ImageMagick.

2
: ImageMagick fatal error.

3
: The user quit the program before all images were scanned. Only applies when running in interactive mode (with **--display** )

4
: No barcode was detected in one or more of the images. No other errors occurred.

## See Also

**[zbarcam](https://linux.die.net/man/1/zbarcam)** (1)

**[http://zbar.sf.net/](http://zbar.sf.net/)**

## Bugs

See **[http://sf.net/tracker/?group_id=189236&atid=928515](http://sf.net/tracker/?group_id=189236&atid=928515)**

## Author

**Jeff Brown** <[spadix@users.sourceforge.net](mailto:spadix@users.sourceforge.net)>

: Lead developer

## Copyright

Copyright © 2007-2010 Jeff Brown

All Rights Reserved

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4583505671926504123)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CBnhL3GICarTkAZix5t0PmrfCyQTq-9uEhwGJzYj1qRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3gFP0FtKl-0C5S9J9PuO7FO1jOG_gxkRx5swQow0qpR3q8HNlzQJ07L-7XKtnIbKGBbE4JgxP8TxdsB8D7xIXWuqW0gH12l7VXuwIZnMBnAuJ93SQb2LcGypbfZkLQWzh2NA4RKZmjkxNV7ImU_SUzH5YzzB7PF5aDzuox2NHo9WUKnrt77vKDhhvpokkw2fFLYPWNdTgjgnDHhi1SbP3fWwgkx4WtMhvhmyymRivkKEVxJqmOs8WnN3qD8AUPrfQdRqYJol0ZKvrpysLpmva8V08aseQ9EB5PpeZT99aj7ABMvWnNnIBYgFmoPdk1egBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljAqubHrrKUA7EJVqm4zBkGu5iACgGYCwHICwGiDEoqCgoIjt-xApXisQJiGQoXY29tLmFtb21lZGlhLm11c2NsZW1hdGVqGQoXY29tLmFtb21lZGlhLm1hZG11c2NsZXN4AYgBAZABAaoNAkpQyA0B6g0TCO3F58euspQDFZiYuQUdmpswSfANAogOCdgTDdAVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjkyNDY0NDU2NDRQBroXAjgBqhgXCQAAAACwC_pAEgo5MjQ2NDQ1NjQ0GAGyGAkSAqpTGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMItMLnx66ylAMVmJi5BR2amzBJEAEYASAAEgJYKPD_BwE&num=1&cid=CAQS0QEABaugfSWQGCkpf2HHJ81rrX7I5vW2cs_w4it15mGQJsXtcyNZIGJvyIZW2Vgy_7VqZv1pzUi7UAWH70rNE5_oLwwXRCybhkpEIQlTSZMDVN76P2alkx5g8KlyNp1FZV9-UTwwMQaoUg7QfLwPGiQ5Iif7Vqljs9qR4wacqopMJ6AjuMwGq72Juf30f2hkQMsms874kc5iRl1lbd2W3LYVkKRQZ32XfCkXff3Rvk43HBUalP5ve80yeAC1pMemgHSlWLf5okg15vmwvQfbsP8hWBgB&sig=AOD64_2Ga1MEjzgdAZmTeLjDG7fKrRLqDQ&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D191313161035%26utm_campaign%3D23395254682%26utm_content%3D789432421815%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martial_arts)_tm1(taichi)_tm2(general)%26utm_adname%3DDaiquiriCLV1_v1_cYM_dRA_pic_MM_tm1(taichi)_tm2(general)_len_p(google)_aMs_gM_970x250_22-10-25%26gad_source%3D5%26gad_campaignid%3D23395254682%26gclid%3DEAIaIQobChMItMLnx66ylAMVmJi5BR2amzBJEAEYASAAEgJYKPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVAmpKhYnXkuMSj3diNVa6HIkcMOwBLELMZjdkFaHl0d5GRAWz61CXIfjpyvt4xpYUvGntxJHh1nRNHnEUFZ3vPo0-n3dh-qnx4_8WKlKtNpi8xJ7NfJQ0vzdSpUB2XugAnAZ8kfVx9TTBqaDUniBQaOxii7gpdcZZ3YHMUlYo-ebjeMQ7v7IA--OQHm8LBrNQWOQ3AITUzokWlxydO16vDS5ILwyuOJAmhKSvDhrigMe7krv7SwQsJ-AltCV0IgdEi16V30-_ipCr3re4YxEwsOk8_TgI_NQHg4Jl121E3hKUBFyv3pNEzM-JV1xwBfk1s02XFICDmDKhsoabmabPogOi68iP5gwU-Ewn1VqsQbY76OjQF9M69ov67iz-Idlo4IpNi9KBim4sWWhNhOEHCtHfNpDe04V0rNjiu4CWBdI42i81i2gEXA9xhhTWA68um-sfJohnBV43ahhG6dUPE1xZpB57hj8PPw42GucquKeD9uF_caEdWoWiqiLM7mDGgmBe1qIIyTZueAbjnE-jnwjrcJ-bZxJR1UvompiImYjC86vGq-lA9qj8nI7LqClk6HQyL6HK24nMgn-eVR6S-kqIco87NZcV_JFN2zAmiIMq-xOFCWcNBV5pUxen1ayvyBNRgOE2uyib6KhMOFHoFWTEMGrKas5tf2wOnrWNn-w72r1Ns2OZ4-f1bTvjtW2kQz3wW6aHl2kixchfo6gMwVcOYy_06Pr82leOClUhsu-XuqQCOc-f8c-zDRMljc_nqhDDvt6tQZUS3UuZDvufqiGgeOCEmnqIw1ZflOeHAaigHomfWN9zPiYq_UahiHII6rQDvhpPi9J9jXZ3tz4WtFfWoagFetI5RI92_7nL9aWQWEuOP2wkWPpnOpe1DkiYpIZaNdfFwYS5AXSMI7pJlIPRPGTEiUj0VCTaxsj_wLKm3SbePH-OQ-8hkjBG2OAgxwDpZAh8cZ9HS9mgpmqOL_bZcq4ETikYT0JyXF6Fd90xEB6-VLtfV2SqzWT1AskC9GrLkXSyCAEVkk3Hkud2MNOGtuAM4Zki6ypXthNMf-aI4zPLDlVanf4_Dl5ZbhAqctuDVof72oKAGK5K50nQkAo_MXz-mCdVozD_VantHGoU2ZCmKKy13h74v7pr8SyLQ4RnsqlH8UZ0SXb0njOO0GDWFHfmBJWc7HQ3IclH8gLNI8MSNnb3I6c0YN4VYPI8isEigGRb17BTNiRTcd24s6qstX38Ukj1bs2ijHXzULcvzPHvV5xBSs5Ba_zzkRUednZkopt5u5mf-Pu1KZCK1aKaf2Q30owL_AP9NKK5iVQYEqWWIS0RXTCYlMQ7XOiTUOuY-bI1_I5DL6bxRtn-tHUrsjS7OESy-Xz0tDFAGSYfOlTJzY-ynI1d52JH6ZpMyrFBrq-Qtzbz7Y4m_xv1prHMGgSF7SAV9Df9gEY36D1g5yDhxFwrtmUFDqEfJk8Q97i5ZhPTaIOrYDp_Cp1WthgiTK2RRvmgpEnNjRA7wplEQkbIdDlFoq0Ez4akRhqtUnBXP-UY1flEmcdroB7PJYVKNi__Yam2GYexFLJAujIE88mJheCAyjRYQy5h01hgcg2f4C6rZMWomyuDFjD-vuVuZyp5KF_cEBOQPZmrRastC4Hz1rq44neUu2ED2oEgmb1DSxOOAa-QQ8A7Dgagbs_STgf8Ne4VD_mH2PAQh_kMMwd94jOQC0REP50Te6gfaVsqFEyZd6KC1XYQIC1rmXuZdzcp0FW8scVg-hnmTRrAeEkZdCW-czcJQ-gJ2kcBFO7sWNLF5aTtpnJvbl8VAmtZTaeFzLNeJwoKHGNkkYBFI2v5OE221_aa1LgMRdGvt-8l3yHPInzkl0EupBfz43buy27eKG2Q1vbVvNLDfRId97w32cqfVnc8uv8LNXgzyeff1EdPexqiuLV6kQ7vVB0Zg3LKIAVmv2lQQj3-32FSzaJYr3PVL6H712tD93BS2J7nfsGmahGLE6uh7_6Z67Dpgfhz7PLu2hrPfTORGTzlu_kBjs7MlDo6BhgP_EuBrdggIvP5nj0Q34-rhFIXJCye_PWsSuQTGh0C0ZdkAhrS6uMRI_cJgCMKDTFPRdOrcuZHgzcV_lllMsbZGmISHR0QTsLur7gYQUrJSWBwmxRjxuJZBOpOn11HpJMduwajcSIztP97WSOHgUmLJnjZq2kv-r1tX4ZjadbhMUHAvyyMXFB31JVLDg88XXSerNX-xA1GDLxDFqbEBDfNjF0XnNMVVVi-w6DlC9cq7iEv_pMODyd9w8kK0lMwKhl443q-NeO2sySQRgdgiYELkux8b5s9mpyNAmqJudpqpVjZXgSVoVQEN7BWyLyuPXxm2Y7MwGtfdf-MNPvB8keTPNLIApHjKCB-tU12maOWqwXSbxZyzznQRmFaFwvw4898sI3I-oIUbZ8LAnSOsj6v-pI0jLKCDhNC66WgqcwSFinANe382U038EHdXjtOPdQMPnRkRRNomAOA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT7aYZQn29Hb0nHJWc2qkKosw3wvGlA6lhybjrb6J6M9CjaSHrC8tAPmI5blHXSE3gl1OQuTdtFeBZYBXtWEeljxVwfIA)