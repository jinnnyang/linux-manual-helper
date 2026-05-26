---
title: "pvdisplay(8): attribs of physical volume - Linux man page"
source: "https://linux.die.net/man/8/pvdisplay"
---

# pvdisplay(8) - Linux man page

## Name

pvdisplay - display attributes of a physical volume

## Synopsis

**pvdisplay** [ **-c** | **--colon** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--maps** ] [ **--nosuffix** ] [ **-s** | **--short** ] [ **--units** *hsbkmgtHKMGT* ] [ **-v** [ **v** ]| **--verbose** [ **--verbose** ]] [ **--version** ] [ *PhysicalVolumePath* [ *PhysicalVolumePath* ...]]

**pvdisplay --columns** | **-C** [ **--aligned** ] [ **-a** | **--all** ] [ **-d** | **--debug** ] [ **-h** | **-?** | **--help** ] [ **--ignorelockingfailure** ] [ **--noheadings** ] [ **--nosuffix** ] [ **-o** | **--options** [ *+* ] *Field* [ *,Field* ...]] [ **-O** | **--sort** [ *+* | *-* ] *Key1* [ *,* [ *+* | *-* ] *Key2* ... ]] [ **--separator** *Separator* ] [ **--unbuffered** ] [ **--units** *hHbBsSkKmMgGtTpPeE* ] [ **-v** [ **v** ]| **--verbose** [ **--verbose** ]] [ **--version** ] [ *PhysicalVolumePath* [ *PhysicalVolumePath* ...]]

## Description

pvdisplay allows you to see the attributes of one or more physical volumes like size, physical extent size, space used for the volume group descriptor area and so on.

***[pvs](https://linux.die.net/man/8/pvs)** (8)* is an alternative that provides the same information in the style of ***[ps](https://linux.die.net/man/1/ps)** (1)* .

## Options

See **lvm** for common options and **pvs** for options given with **--columns** .

**-c** , **--colon**
: 
  Generate colon separated output for easier parsing in scripts or programs. N.B. ***[pvs](https://linux.die.net/man/8/pvs)** (8)* provides considerably more control over the output.
  
  ```
  The values are:
  * physical volume device name
  * volume group name
  * physical volume size in kilobytes
  * internal physical volume number (obsolete)
  * physical volume status
  * physical volume (not) allocatable
  * current number of logical volumes on this physical volume
  * physical extent size in kilobytes
  * total number of physical extents
  * free number of physical extents
  * allocated number of physical extents
  ```

**-s** , **--short**
: Only display the size of the given physical volumes.

**-m** , **--maps**
: Display the mapping of physical extents to logical volumes and logical extents.

**--columns** , **-C**
: Display output in columns, the equivalent of ***[pvs](https://linux.die.net/man/8/pvs)** (8)* . See ***[pvs](https://linux.die.net/man/8/pvs)** (8)* for a description of other options with this form of **pvdisplay** .

## See Also

***[lvm](https://linux.die.net/man/8/lvm)** (8)* , ***[pvcreate](https://linux.die.net/man/8/pvcreate)** (8)* , ***[lvcreate](https://linux.die.net/man/8/lvcreate)** (8)* , ***[vgcreate](https://linux.die.net/man/8/vgcreate)** (8)*

## Referenced By

**[pvremove](https://linux.die.net/man/8/pvremove)** (8), **[pvscan](https://linux.die.net/man/8/pvscan)** (8) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUx8aWJ9MHzJwH6AsWNh_5gasQzzCBaEIcTcKfCNRdz9Junyb88vrvQ6POtyNiG8M7RsaJVaOH2Di7DEwTS-gujD5_CKLNasNKiC6zOFyY-mLGICTGpb4GmK23K6s9HCuG2Gi5_v9IKF3XUbcUloSYfoIaG6E5jwIEeQy6o1kWT0BPPaVxg558mxXHXRIOynsIMXtFtHNIOAWGeJTeazpoq5HeU65VmrGosv-QMoTWywB_sOF7aCGGyPmQHfgVIzMGjCixMRE5uBtlxBBESZ8ByDbWybmxxHCq6pdPU2qvjFTeXAG3Q27_D5Y8Dhpctt-hhcWaS4qQ1HtTj1On7-UZiPxNzkiM9cNyYqfS6DG_3gjZIXk9lGYINL2cDzbkOnbqXQvp_n4EpCcA1CgZSHvfoiLlTLJgieKpGQO-CGuMoaXTtC09pn0d-OCXuUxreMpVbl3TCj1WFy4fBOiwMd2vZ74C9L7bWvXlB_1VlixAE9-f7G1vT3-FfpdSzopf8608ew47VpyG5vO7PAQHgMSA7HOb7uqAxx40NIQ-QfAyF5DSCZffjQBex5EWuXU6-x5-VrKaF3NA3mYqRTMmi6InCelVMEyIz8uk6ak9cUhJnYs-pET0UVt0bQSmtwHvyU3siOFW0iHlUSQ6UI0qX_Ae5WIExbrm9Uu0IFRGQPfauY0UWRBacaAV1tspFnrgIWpm33mCqaWU89p4Nl_I12Xko9iL8-RNkzHhnCE08yuN8bjwrZ9sjAWsA2lqc2etZb2n-ISS-lbzxyBTbwUsHaMk2gpWTkEgt54L9IPCpX-TCU2nYAjdphIHNM-AtAiHOfIqXiyOmtMyjGap7VQb9cvVb7YQmvl1n_KKydPGBo95cR6eyKnJKHkV4w9Z-xtFKy40TcqSlpWZbGl3Yr13-0URlxn7fYOjrej5cb9_ezeTxym9HkWhHJeDH57C4uZDcZ4E2zXqqoxYwJS_2FOFoDyJhk3dESQlqoHrBRTGgzab-iSZu8CTMfHnx46CbwfXfQisx4bQxu-4z8MQd6YAdUIYLyX7Y7vG8ab4JhExLCv_4KTYILgdlHdUImor1k5xE8vJVfFc03dEB-XUQTvOP8OpCglf4qC8-UofpNN_vf8KrSwbZ95hn8JVOaZaJyim9X6Jl-pVYcnBZXZUfctNdx17H1NOKyq82RE49a8Xs18RNSAm3DtFDG-76UAcXjsorj0KexN3sR8Fr98LH4GGx4bI5QMF0UZvQCdzNqT2o8ZWRDOcWsKbEDzNdM5A_U2RKbjkTCUPNxgyI19M8x4GuC5En7gFjm3E1k6X6TgLlYzEoetYjPvGO0M34_FsWALkVbmswtVdFEZmHtLwaK4No1gozG8YV0-XNHxlR06-kDwUcUtg5VvfHnnT9Fv2iYCthVBLt8hlkVcaLrlyoYweAEbzdDBdqaqK34XqMvpw7gDAMx1zPcgHZuAOYVYX0vfkLZx4PZgv13a9Cm2OAHMJUSvBBGK-w4ZGlY9C1LuzPFlf-Ud-wiBKm9V5QEaO-aqsVUo24WaoYAB8_WIjdS_r4ZNJP4gnw0qMQmanD6G5JeDsDjqL56LI3UjCwfweQnoyEWKdXUaxhgy942t7L3KAZt74LGYs_q0ay_YQ-AUyn1rhgcA1d7Y6UpcS9DoiikHTgBZnUQrXutVeBzilbjYS1MfH65BKuSFRJJ9DhtkjaLBExOgJHpIlklSyeBXyvIrBGFctJdfNuERdLx0RJ914_nplVYBzAuXjisB_ED_696lHqVez-E1GA1XmgLonliPPWe8PUqXKTlSQNYk_zO-F0aO6O_gjLORlj0cPNu-DjU9fR4qfGFS0lyuRNuHbmQBw7OnjX7EVfnPFBrirFwYUobFePETNyqERbkDdUGBWIp59IEpwqkmkNTkLyMwp_fo5NDEEQekgq5wgJ5cwLroCgW3Qm6OcB7tZILmn1JkGtHYtsG_FjqwwP3X5yqVfKnY0Oeb-iLIIY8cFwhTAAJXb0BCaZCi_cgefAeN3h80Z2YZJvuqRi1BwcrES6zkbEJulnZmbsztlJYF5BAbIxVw1ttGd1ODgcStibwhHionIjIz27op4gWldVTL5MYyiJvJ64M4bXnuxrmaj_JIOFJ57jadb9zIeFGPgucqg_19KAOXTsUtWmp9dLB3S0TqFtMuyAFMVr9dfQ5fqU03Du45lNCatZXjhWtfKS-glk1t3tmhruqobXE3x_Oqz7SiYp4Mmi0ZJScvO1B5kZL_b3CsU9tm5S5teMVC3xnq0P88_rwap2e9lMj8UaqKN0WABuwpVPGAWtH1oN-IpgIGT35hxybwVRm_Pj3pExf0D8pOaEG9eROIYr6ipMrqte00FahCDXo6PL_5RzHnNZsvQM5-gqbZQ7Yoowm8B6GeCg1XHQiutYmLfJzUl4bCqOGi-Uq82l3qgkO5dNbY5leuGYNGbs42_QIM6ZvxbKasYjyKW8hQ-AMg&opi=122715837)Learn moreReplayLearn more