---
title: vfs_time_audit(8) - Linux man page
source: "https://linux.die.net/man/8/vfs_time_audit"
---

# vfs_time_audit(8) - Linux man page

## Name

vfs_time_audit - samba vfs module to log slow VFS operations

## Synopsis

vfs objects = time_audit

## Description

This VFS module is part of the **[samba](https://linux.die.net/man/7/samba)** (7) suite.

The time_audit VFS module logs system calls that take longer than the number of milliseconds defined by the variable time_audit:timeout. It will log the calls and the time spent in it.

It's kind of comparable with strace -T and is helpful to reveal performance problems with the underlying file and storage subsystems.

This module is stackable.

## Options

time_audit:timeout = number of milliseconds

: VFS calls that take longer than the defined number of milliseconds that should be logged. The default is 10000 (10s).

## Examples

This would log VFS calls that take longer than 3 seconds:

: 
  ```
  [sample_share]
  ```
: 
  **path = /test/sample_share**
  
  **vfs objects = time_audit**
  
  **time_audit:timeout = 3000**

## Version

This man page is correct for version 4.0.0 of the Samba suite.

## Author

The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.

The time_audit VFS module was created with contributions from Abhidnya Chirmule.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW-wyU0XNpMzsfFximGLq043voHhzPvodfl8YuIkMwd45aNzyN0pLtR70R56ww659oBdWqS_idgkDQAnDTGoxMgav_n_u25QF6-MZpvStId3OQw_O3IntCAWicEGvRDShjTyIzOv7vqaudCJH0IgFFctPCamSs5InjquQ_KeXtN9CjJy1vMEyBo8SYlpCwH8BeIierBMGerdCw57L6Oub6F3Myg0NmkYlwgAXTjUPVHUn4nUaVorjZ0x3nNrLcf5GXaEkDnnbecVqByuNDNUwAwLTbXNIUg6TZXvu5CYpbqzhjjbp9oPE8lZfHSDKeioSd40kCpGFNDnknurBcmGmTBiY_d7ZhzSirCWst5uw7VkA611yR7x64T1YG4NsJMgdSf2ax_skpG8YpfOQ3jByM2Yswr_YGMQgd-p0i4-FeDKkJbXtgOcYaw_IeLpR9MTvb5jfD75uahiZQ4GnHqqZh3RDqScakBApduQX1cliJMVvabK-JSOgLiQpvCDOtf0seeAQTdTa6x5UUVAmLM7ucnB-90KK2YuFWtvKmlyA-8_VS2-DaKpgsgoRmXO_eltyEVnna00SAgrjm2Ob5hNyPWvBp-NnmJPYM6pqwQtcJ8uyR99uGFsK2Lnb4GUcrQm7IB_jh5wG_N_vT95NNysnoxwW0TlrxV8sJ-9x8AKfjxmcGxYoIKDOdr3uEx2xL8z-FM9joIg94uQAH3E07Zr6JwMQvdmM320UMf3QqFDPQUSIpvaIiE4rvM2yxbddzirBoS7hfsT-h96EUIPjCAYkBcS9R02FnDzzgsUIms7DjI7RV9J2GhxvOd9vtYK-b_Jupp_pDGedosZGS7TrJL3CB19CoF-m7-gAZuHN-6NtCpt0_5dpP3AXBqZPy73n0iKxmsn8GzDYcZBe0Z8StT80wofgHkOtKQ9PgPPKrb37RCPSrbcuvqhmEIHO7EQtaZ0atsImfWWSEpwkJqUE-VBuQEQB7poTXTAxBSAQlzu1O1d9aEq-oxfGZetPTIMmM09oXel5rac8x0pObs1FQbx04C1EW_knaDIaVAIpieI2dnVrLoejKFX4LqelyaPDN02y_uw01tMhlEUnYkweFYSGedTdxg-BeembrYJ5frdCJDuv428rD9fJRavumdQVZ6o-woZtlpQrGnaqJimbEbA8UNGk1006Ge6-tSOYab7DrcWPJtK2n3Doqd6SEIwzTlMlgb2fE6HMWRc_KEDAF8pQArdMW4-WhvCRfvO1g-0C4gutGPZ3G8Q6ryJGSCIb43d83nMaiDkw2Kt7BmTLBngSSnS__aSYt3BkLhydxvzOIlHF97zcD7YcjZjaVBaZRk_1c-Th7vRLvqjkXAliBeBsGbHiUykYu-ERzkTFt-s-y6Ll4QrWkAhkxmGf0xrxWNxvwEkWx8SSE5X2F8L84nZTbiLLU_iypEp9VkcgNWEf_Ky5SL6sXyrDqdp30Pm5YtSg_IeO5p0Vz1rxJn_f7QyomBGh-TQLK2rZlxA3eRwt0Zk9A2jqd3bBcDnYMMEGzzJLHYcKDVS6ky68yPipzDch9Jrfy_5ElTvP7URd5RsFXZt1WafYT3ambb0VhE0FmmNI5agGtqQNSIELcBNKj_VpZkGfG5FmgCP4xucnOOUX9ir2sNrkEpPc2ellCyi8I9MO23EVaDVwZ25idycljX4O6314cmmnLNV2NUr-wOtRMV1UmqS1TjXXrJ86TDFm92XFtZ9NY1Zu9BYJSbq_VsZQ6I2KwETBGGU3uRfX7g14E0d-M8aPDYZGuvTUb4k5BHuy-qKEI-6GCCo2HgbjgvlxD5XPCwYD7TIkdWRrl4V8MLAUVOtnxXqcceb4v3TLlgCQp3mt4OXlXX6jwrXLCTnEROA56h_rSiZp0gkGEbseZPEduAH9Lcz6S25lQsTUbzUEX1D57neMyRGKMgvmtfIRMrmpbaz-wIOaxy1p3Y5hO9dzStK6E1DcsfIFqwdq_pDH3-2o125_RL5Gjf2xhAqRZ6YBB640EDn2KNoQkLp6VBjE9lqKQ632kCdY4ErcxXTLM_r7h9GFthuPGF9My86gOuFTfpemsuwGv-f3Mog0k6czuoi6ovw2yKsJQJM1_ZZxwgqEpXN4Ryrt9JRf1gSgzBgrTCQTINFbEooBwIodmzoNP8TzIre-Q_Xbo1HxJIP_02HrFQZJBIYsIL07h0daf-UhSN-BE8oLRQcewFE6j1Day9x58Nzs2EeOBVh7nfYyV-m6Xm0hw17uM926aKF4PcOTdP6CsJ4HPhhQuWQUISA5prLD8nWwsPm9P9gjFdal-otlnUXpY_6SDI-whXhsR4WqcspxUc3UYTv5fGsT7sqKOA4eXrp14m6_kiaf8KMvIBrWew-U64Mj3EDaeP4fmuwfFF-qD-ehdnlT1HYtuI4FVZbg3nBqjcoWpRETxvQ7zLpqUJVsvgnAUcNxWEKaY_ZbHKlbbDZgiWAzVTsp4EKTz29M89_vhjwurvAy0KzwpwWDVh9WWMQbc&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQAKMQcNnV1PDkX2atKYryz6Up-X_wO-M8qUFuoUptJABgdf-oCTiIzGX7WCr9M2IgxDgrk4fbwaYFH-8wx94jfx1UjEg)