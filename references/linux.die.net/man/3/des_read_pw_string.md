---
title: des_read_pw_string(3) - Linux man page
source: "https://linux.die.net/man/3/des_read_pw_string"
---

# des_read_pw_string(3) - Linux man page

## Name

des_read_password, des_read_2passwords, des_read_pw_string, des_read_pw - Compatibility user interface functions

## Synopsis

```
#include <openssl/des_old.h>

int des_read_password(DES_cblock *key,const char *prompt,int verify);
int des_read_2passwords(DES_cblock *key1,DES_cblock *key2,
       const char *prompt,int verify);

int des_read_pw_string(char *buf,int length,const char *prompt,int verify);
int des_read_pw(char *buf,char *buff,int size,const char *prompt,int verify);
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWegbb1fpptRSU2Dof1wEsuIdP-STQWR81wA3nUTEBLOCKbECaSUtMx2scLsc5v76X7VWWdmJQOdAhEk3MPkhA-Q0ni822GghdCI18M0HVqAcqVjkDdDtLGSOjI6EH3--OjHQHSxPp8X7tDOC5k9fjm-7XjtIb5_v2IL_8TV4YNqpr9VVy5liEY1A4Kj4NBG-beNA-AFXBNRdDF96hhuXaiI5zXfaUpOR_is5OdyPeSCyMCXH5glhCtJWBoCJ7sa3SsNwVxLeLqcrWuicgECgDZAtvD8T040ykcNdbaF5OChlUopDqhCEmIY_qliZ4YPpVgMT3VWENGKn3zB_fBNMny-ZhIOvc9-USkdACf8GAg0HFnIeMGy3hUUbXfcz0l8x5RHxm55J6OPJmOG8I2LDasu24T_0jnWdS0UVy0x2r2L_SPyRG0-UFqwg6jvTyysSz5_3AEDjfqkdS2KYmLCYbb_zY5mMhcLjxPs5mCiUnLNoTfKKWmC2CpbN1i_0hr_Dv9ym7YiHERCG5Uu2YXipPy2tHKWeTvwoA522MCk-MimRQmp1fPN7GDy13ld5yrAUoRtRx_rXUHf1JXdJjq3p37dNFLbbC2aA5-a9zztP06WkMyFwhSi808NzBuVElTLHzwhYSmn-CMWibsRQEBGSTk_rIYcNwH07w3k3hFUkT0kWgcEd7-sbB_wyaPeqC6Vo22OZhaNiJpXFrsBgyJcqcUPNsl3VLrW_l9BFRYE1CGlqWJcTRlsE-ncshQt6BV5mrdbqJM0Py9Xd5qU-30e-4D84WgIob31Y_KEdR2gJCLPbyThm2HG8RbcC3p7qmLGVecE99H13WqA4U3kefsssFd8RCWI0yR0mbcBSstjwRcS28bruzFWMb5CGmR8XswGtNk-IBFFTBdojtoY5Kk_lBbvMAnVnsTqr-9YjHVevT1QMmd18MDBjYxWNfdAlSlL8Lg--1MS8kpw3TpdTlcV0GpBn-XbC1AWSgScDQHLIiT7adjmRz8L_Rrds8Zr0b8NFTkRVwUtjBwQHAtJtpHEY_Jic-FjOLb69mxmz8Lab0EXU9EtKD3HY8LEaT0gnTpz1BoG15nt61DLs5vtycX0mLXBqjYOn4l4LGbnZZCfEH9xLdSCJL8hNMngnYys9sHfN2WO0NXc0ik6bqVAvH9U7ueAbb1bsgplqLpORisFlkpFWVFkxi8Xr1iJIaO8Vnbmg5lWJsM4mQsszQ70g6pxGy0-97ljGC0uX4D52G-wfGubZyv-qPEilphYMqRpgMhrbRALaqgRI6q1jm3nerGC-y5Y5CPFygJ4OexKq8P9jX9uqjn7nwYIvgs_CnGLWt0yA1H75huW71Z4nryIXyIEnF0WKMaZ13RF2INDbuoMW3oKe4RQdjTlBiUfaAMRLRqwPgGifjQTFQMiFj03LdUQUtst0gKd3O20Zlhabud5elYQCcYkJJ4-Rn9vloI-AIEe2hJxlPfBMaYUli3sbevmwlWROk1ojfP01MPVZaFwQzQZr3h3UOArY31Ewr6B-skdMz6fiVFPMWCA7xulLeFUlo6wc_M6E4izCgV8QI8m7BiQoUGIpSabNnbq788gsLBe2KHqAdfatS3srq6S2SLb7n6m0FmD8tzD1WIqYsG5dj3sUoDERHGtOKRwgBVyZZHDgVQ4acYV5DhfD5A0cNTGgu4gTygR0FYFRJkbq_yk0hUvTqG8X7srykJ9h65YT7UH3pWguVLqampLviHE5oRg3BQo-ALrIvOIqID6-5FvNpmtEi_qN13Ih8d8tEZCkbPKoVw2xdwfthNEdGjIG-Ei7uMgEaceEXq72QQ9SbnXUILM-xAD4GuXW76kaPrcchsvmQqUpHVwAna7C965YKoa3z10DOr4Y5C1BCSj3mc9zzCxihmdTxEvHuk792yK0qB4IM7SrLasAGyqunmdhDhOh0x7XUWDj9MEhbI3M0HUsY-y6w5NHRG1OxxEFQys8igy1bAYJHZbG2-4ya-NvMjPuJzRvuI_7iH-VLqRPFHASrw9NpmVsbkmIecIZDfK0UQ4rIXH7Bis9iY7pUiJqCmclbe-GZ9yx4DjF5VDiAfpKAWixTCRtI-gggBHSyotchti8_Z_UILsm8AbSNHrlcasZgZAVznTiebsKeJ1d6RLkC8ZWUHNgJaDc2w6oJrwBEkSclMW6nYoZD9Snu4cBvlOdpvVk2aLY2Ibj0I0aqqB6ZggcwI5JaZR3DXthnBMKOaXMqBExb8Non51DDKxjG-KPdUay8Hl1hpysRwekoRO53A5jW9o-4YB9eZ39bJ0sxC31H0SI4mgAr9m6HaPT-n_q8AbpO7c2AUozxVMvjqyWfrIZIn7dzdjt63bThymxCdHV3bKHQUBXVfa480Qi5vkf8e598r-sFPXCPoalERckPG_xJNmDhu8DjzhwLoV1SpPoi1J5dBFGP-PTFIL__3kma6UhWYWVDUYZCUyd4q_fOOiCZFVL7QfrOidgiDEBPEk1Z-c7szvQ3Oug&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaR9qDjNBkGAbv0Xz8KxVCiPMy_IeWj7Rh07U-8WJvEL8bx-oYJdQ8EVa9FLNVuWvClG3BPbUPfIk2W_34UtxP4aYvV9OQ)

The DES library contained a few routines to prompt for passwords. These aren't necessarely dependent on DES , and have therefore become part of the UI compatibility library.

*des_read_pw()* writes the string specified by *prompt* to standard output turns echo off and reads an input string from the terminal. The string is returned in *buf* , which must have spac for at least *size* bytes. If *verify* is set, the user is asked for the password twice and unless the two copies match, an error is returned. The second password is stored in *buff* , which must therefore also be at least *size* bytes. A return code of -1 indicates a system error, 1 failure due to use interaction, and 0 is success. All other functions described here use *des_read_pw()* to do the work.

*des_read_pw_string()* is a variant of *des_read_pw()* that provides a buffer for you if *verify* is set.

*des_read_password()* calls *des_read_pw()* and converts the password to a DES key by calling *DES_string_to_key()* ; *des_read_2password()* operates in the same way as *des_read_password()* except that it generates two keys by using the *DES_string_to_2key()* function.

## Notes

*des_read_pw_string()* is available in the MIT Kerberos library as well, and is also available under the name *EVP_read_pw_string()* .

## See Also

**[ui](https://linux.die.net/man/3/ui)** (3), **ui_create** (3)

## Author

Richard Levitte ([richard@levitte.org](mailto:richard@levitte.org)) for the OpenSSL project ([http://www.openssl.org](http://www.openssl.org/)).