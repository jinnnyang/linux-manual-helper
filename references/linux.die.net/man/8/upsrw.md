---
title: "upsrw(8): UPS variable administration tool - Linux man page"
source: "https://linux.die.net/man/8/upsrw"
---

# upsrw(8) - Linux man page

## Name

upsrw - UPS variable administration tool

## Synopsis

**upsrw** *ups*

**upsrw** -h

**upsrw** -s *variable* [-u *username* ] [-p *password* ] *ups*

## Description

**upsrw** allows you to view and change the read/write variables inside your UPS. It sends commands via the server **[upsd](https://linux.die.net/man/8/upsd)** (8) to your driver, which configures the hardware for you.

The list of variables that allow you to change their values is based on the capabilities of your UPS equipment. Not all models support this feature. Typically, cheaper hardware does not support any of them. Run upsrw with a UPS identifier to see what will work for you.

## Options

**-h**

: Display the help message.

**-s** *variable*
: Specify the variable to be changed inside the UPS. For unattended mode such as in shell scripts, use the format VAR=VALUE to specify both the variable and the value, for example:
: 
  ```
  -s input.transfer.high=129
  ```
: 
  Without this argument, upsrw will just display the list of the variables and their possible values.
  
  Some variables are strings, and can be set to any value within the length limit. Others are enumerated types and can only be set to one of those values. Others may be within an allowed range of values. Refer to the list to know what's available in your hardware.

**-u** *username*
: Set the NUT username for the connection to the server. This is optional, and you will be prompted for this when using the -s option if you don't specify -u on the command line. NUT usernames are defined in **[upsd.users](https://linux.die.net/man/5/upsd.users)** (5), and are not linked to system usernames.

**-p** *password*
: Set the password to authenticate to the server. This is also optional like -u, and you will be prompted for it if necessary.

*ups*
: View or change the settings on this UPS. The format for this option is upsname[@hostname[:port]]. The default hostname is "localhost".

## Unattended Mode

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVcBzcU6H8KWiZmyhT2Kx4OB-qGPLB7tEvsmwVD1fF3kQvJEFGet8jsOBHfrZS3xa8dO_0Db3BEPSCb6bS49EQWXGkkG_qgCKuM0ClQFzTh1neSPyUs0vy737Ttihw03Jn2y_2pg9p0CfVn3To_BwhaQm6WNs_HvtCNkMyZHyoDwx03rDnvVn1pA1I50fz_4hMi_zt7QeJa18OCDwKYf0aP05dDvkstz7S-BCwDsZv6FN1CmFA9FqGl8jMA1eVWqQExj-NKyFK_Im_Fq5iPue14znQOutaletPXyTVbuAKsNyIl_LlkDI2gk6YyC9ipNPPdA9d9FN9q1oVKe9iPg3Zm4te8mGxq2HhOpSolE2vhXdH9uowoohejdpIrIWFLSuTAzfv5ZhUmEtHA28_Vb5cjPiIKzkT2Uir4VZVwkmErW5sINfo-ogH-V6427x1r89FIzLIC8itNLz4nMPAUZ3M2iSduq6UndYRjiggkB217W61vTgZMRchSaZw7AO59pq89K_4KnEmu2em0NmlLjDBjePug_pLpR_sZYuiM86YRkXUN3XQByk5lDF1J2X0-Ul79RYW2DP-Vd-KQxSmVQ6RelP9eRUwmgoX7Y33YA5sMDvJJc0OtWQXS_KS2qcQJdYaD_sJajLG80SzcZm1MjuR4GMOzEh4j1HX3gYeLgmJGx9lJm4EeWJWxa9FSZalNX7xD8nXNk-a8rzxNVibUJkWdX0Eky0EQ3hZYInmlq1qy7x-XJw2WQupXifDUZmOb0GASJ4O3mVkAKoGmYx2yB1I591Xg_tDoUcVousxG3Ynma0bgIlNGPk9wSS3eUBkudl91MdyDZa51ew1BO8BsogfdE34qIttkl9XZRB17QzT8GvMnIvvqnp-c3kelkqRWT2DteFFERGBaIJVFp2xtzivhpQZDzw4_adrRgNHVirCZMCGwejdA6n_W4wLwDlWdA2qYyqMMmCXlCOPUOeDokAA_DjbuaSaozEYbKNHDNhOawrHvx7ZXH56lVBuUrjmMz4sMLrtvvoNI8XdgmRbZ0xSKdPfsvZDIJcfP1UL5Qxvj-r6AitgVswPGWVeFozADONYHMLtiRuH1Kc7_DoL495QPbMKTKdt6pWsxZyk3DSOB8IvevhNYj-uqWlOgVFF1fey2H0u47Ruju5nbHIrC0dk7nzLWsfHD4bxa1DpNbLwc7iByFSf_-OfnYvvzNzDX_SenJb6V3-XsFvxhdAY2zv7uawn-Txo0XoADFEPmpppAyHa3E7fN02LUvgsXh4_fdaHjHHqXVmfZIsMHNzUZe93P_zrsqajqInSm4O20XDsKjMb7uB0J0SSqsPb-mHEOhAN6w7KiWhc-CBQmc2K8YpZVkmAtImXdsxdXp5fxB6OH0gxHlvd2QYSWYXc5aSpl14ZoqKOBqKxPIaii760PyUQjwGBonGlRlnYs5JHcuNHdmgTEd8pBIcdlP9L7FwMo2mjVsX91sgx3VieZlLHOAxPh3G96MFpMPIkOU-znOOrBec_YqTb-jUY-XJIn29ChH93rWy32bIvl3HsqvwnyvR2-0tb2bBvZkC0p88ypoEzfkBPkgTd3eCz1NAmpHRshJnOeGeYwyQV375O-YWiMrDzBo5LW1w17pjgybJ11w6imOdF-FgxX1JRjscaVEFZxTh4TVqF-Ezgz6BMI1kX8ZX1PA8URR0oapet_SBIZlvPTkBCKltP64-i3lnOENv0ix867RHatS0azm8PYM-LuFLKDu1gTVAjdmtM8Y8YORz3hgjSlbBrG5OGI3YNwNZTnjSljUtcfrvGItl53VEChSu8cPPgzFhQ649EMQUb74ZZwlYTrMiWoLKkXi-uFwgVI-_b5_6DxXXPnDnNBhdnDpltcIjO3iYp5yPws47XLSdlDWoZFYqIFDDYyytX0ROmwYeYE7AazD_tuJsnAVs_8dLCutYT6vwnfl2eE6GMFJg5ZCWkq_34-gD1-d8YxEayompdPo0vH6RG-8Awhx5fAWaggIfjODvvtkOogk6Shd3aVAGTsYptOJBnAqc7pRwF4sEL651AmjUaH9n5HypRCAyzPmUB1nheZbO_i2UgaQF0TZJQP2p9p1RjMZsjrddWTmrFWFrP6JoiJZ6dfRSP5VJFbdjqEKgeOD4j6nKNqs_MznW0huYuUxKjSmoUAjRYQBIrI5MlB05ncNaK2SzMpiNtizsxnrb5G3eWMBdVCfwLF1Kywlz_SEi6lhnme3yMpHeqlZEKP0OdDTezg1IjtderMNGq_0Fik1dSJXzENniToSQ5A2IPKQ_eIZZv_EAWu671hmpo0cU4HJjNJp3eTXFoY4lEJqC7_pAByvVZQveAnFE3rxmHjIl0lkYq6C1qL056avdpJVqcjcxCq6WvFWZEIQFXJBdMMPSZbQomF18q2l-V_TTxouf0UOM-kQci-7t6x5kb1_cm34GJnGE4TU1bsz5fDWm9GfJZ-tSoxU1qr1xtRzqjIkUTovbgzhE30foDVYChlKZpJRGs7JjF0-v9w0VBV3KnsopJh7P4HjUAGSzxEfDPNIXMzxo60-EFLF_v3KQN3QCuwT6E&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS9NqJ56Qm1Jb-qRzgu8EGTztR5OSl--OwyM6hI1I8os-vARfgOnH19gCdkHYlkFjPizCUFdC00z4Wc8oefbeou32uW_A)

If you run this program inside a shell script or similar to set variables, you will need to specify all of the information on the command line. This means using -s VAR=VALUE, -u and -p. Otherwise it will put up a prompt and your program will hang.

This is not necessary when displaying the list, as the username and password are not required for read-only mode.

## Diagnostics

**upsrw** can't set variables on your UPS unless you provide a valid username and password. If you get "access denied" errors, make sure that your **[upsd.users](https://linux.die.net/man/5/upsd.users)** (5) has an entry for you, and that the username you are using has permissions to SET variables.

## History

This program used to be called upsct2, which was ambiguous and confusing.

## See Also

**[upsd](https://linux.die.net/man/8/upsd)** (8), **[upscmd](https://linux.die.net/man/8/upscmd)** (8)

**Internet resources:**

The NUT (Network UPS Tools) home page: [http://www.networkupstools.org/](http://www.networkupstools.org/)

## Referenced By

**[blazer](https://linux.die.net/man/8/blazer)** (8), **[megatec](https://linux.die.net/man/8/megatec)** (8), **[megatec_usb](https://linux.die.net/man/8/megatec_usb)** (8), **[nutupsdrv](https://linux.die.net/man/8/nutupsdrv)** (8), **[oneac](https://linux.die.net/man/8/oneac)** (8), **[powerpanel](https://linux.die.net/man/8/powerpanel)** (8), **[tripplite_usb](https://linux.die.net/man/8/tripplite_usb)** (8), **[upslog](https://linux.die.net/man/8/upslog)** (8), **[upsmon](https://linux.die.net/man/8/upsmon)** (8), **[upsset.cgi](https://linux.die.net/man/8/upsset.cgi)** (8)