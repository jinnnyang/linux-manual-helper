---
title: des_read_pw(3) - Linux man page
source: "https://linux.die.net/man/3/des_read_pw"
---

# des_read_pw(3) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUWmI39saSWeCisR0zZAR9VNSMjXwiozgvbOX1wizlJtc-H6E9cw8sBtlsg-nZZM55foP3Kbf277bVtOndVBNeeBQjxcfA1E2UaATPXIC3SVCY6rC0JMfmuRU_0PsWdSdxNBGg06zYW4Ae_tgPH6n5NcvPLhanxy-IqivDFSYPOJ4PqaCT1lr-xw3tueklv6CPItGjMxwTYdCcaOJtC_X7WC32_Uv_X3CBHdvzEvUywU6TDFsjfUnDajlAA52eZUMBc6QNGweWiFSGys1zOCBgPxDKdnxFDGCn1NYMdPsK-AoBmbCDWZ6VPKRRJmJEGXv_1HSkmAT2gj2T1IlTAN6aDb4myD_XTCmcch3mCHH1osgRfPJcqvHGnc7EwvsPSX9TElzsfqxLdwKIhvm6IqKyz6xj8t9F1JS-G1lIOg_sUl91LBAXXfDmI3A17AshQ_FOTlLC2gvNZrJELQC9c2obS5VSV9yR2FvxD3EBVOXiWaQU_j-99eQ9dLeWsAfghYGiNRVvTEd9JZ5cGvksH3WlqSLYEo_UoE0YHQXnoWtsezcnypUu_hz7JlStxe1PtryRn8odlc6S2b_YICZKScw4PYZy8MmnTQxDub1IEAoqNT9rnc9S8FzAK7wgKKF5fS7xb3uje6LUoqmKkuM0MAMssEZ8jze1sYyLKyihDukQWyxFpVQY5KbMkijb-KEC6Bj9lN_bXoCU1_aIBnaXyVYpCIVvcqoMMcjOFoYC2i5QToT2YWnHNiAqiD8Gfnpw7nCyKJg1lzfB_HREgaGvUU0pfygETnu_YbCkBHSuvK3T8sXBPy8BJh53h8_TTU6oHfkqc5ov8rlppIfTmI62jln-rAjRXUD5VLgJu8cTwwvdYscai0BfndnferN5W21e3KTNI-pSouVFCd_pV33GYGBQFf_1RxAmPG_J39OlJesu-xEpbegFlXyNkGNII8q8JdauZk7diyhz4QbjS38ePJWgcbgaFyZWnXWg18p2723V-nr6OG4ShzR-JIU08SplaPqSMIUYJR5Vtm85gC9e0nYTlxyHvMyO3TLvXeJKFJ_M08sjuOIVB9l1jAI53f2s_AuIbmYBPLWucPhPNMpcQqPMfA-7SFzhhBhA-jPcrkXofwHKX5xQlf-T3UMrVXe-GH98Qi3Fkcn4CBoLDWI-F5wVGxP-81h_nda79kOVXSX3umbOsjnmh0CtLh-WQvkFW7_zh7DezzQih6MfPdj6iddGGk9asyGY6NF-cz-heJldXdO92PLyRVwj2bktVmENkHH0yBeZgMiBHH3CBz8b1IttYS1tCEgPGwF99zONAk5rq78Lq_7PP1u70x-FnsmOdcde4SjOY5rDBtyMZMIpqfb9S9903FVAfoJr6oIl2X6wRHozlK3vLxU7Dav05ENxZaS_KksmnrGvO_4-GNnu07PPZFNDz218hV23iVcG6-8tbimsYc98IqM1HII_z_jDqflgqQ78VlmF7lLd2uJtUJulpr3Z6I9BWDm6f9BtSDVotbbKUaSVuo7DrrHF_Nb2JaLJnYjX6MoZxaKtv2WarDNr1GN3vjlhxM4rPuxNQojmsATxHq_g4rmx72LxUlKIK1TjaFiTk-z0uhUyDDSlCN6b7A3ljP4MlSjNRq7OdE1zYXdw2hj7wxlzBNanD5QEYeGJuuvsThhTbtsQeNXqkYtq20Od4QcWqZmWS3j7Xz59VBySwkzEefozWTEl1p3lxEu4BYLdP4f9BviOUgArk1WyFfxsn439CIbSpvg3C7BDxPQ3KUrZP8wXPQPsDTmzCCyA9E8e-q1T6_dGXDWfCpup02jvn_915Baz2_77r3ZMUShUg9ZwxBI8Q2G66RzSld-x_FT8hjMEqcJ_UuzdYPeQQgJGWiFBpiot1YtInd_UV1dB6eM3mSt3_e_DGFQPjmsek4EiQibc1PitbYg8YO4NLr3E0WlVnHKvMIWG66Ol4w-6c_VyW8qWAEpTzOSqEKjv6rxYQrSfYQ5_zplA8Ep2sIQX_clsneWOnleZXJRYO8TbNdAs78w-kFaEiez8VhyPFXh7W7bQ1NOy2aJmJlQBU9zsK7zQIKYS1YjS3IpQE3U1Bm0Ad9UdbW5F65X7MOp8tHUyK_tyQ0ppkdtD0fjXg8G9TuvwHzH6FEC_oa7QLfWjxYjtQ_0vrfo64lxOY-zgbV0TtBtLjCF6rKa1VLXRuoTme0IzUl_pXFWlU-ALxplujNjNPxndjwmeBQZxGYNz9ZQeVt9lCKO6TptcVwPxc0zID_XCzkSWiOYwHDuFRVoLzlcwVyOqhUx-LykNe7u6GsSNrmiwgMZPS4DBTO38rCI-FiL9pWHCasMh-baklcn2r-ritBwuae5ODKNcGXTtnUpoQv6cwmvVV07sgT9NAnXGNGNBMLA4ftu4gLlzzsSwZarnscbW5QV0mFb4q93gncRx1exxj6AWIgyoKw9nVNkGUKsh4YNZPf7_T7M2bjIpbg21jGCfouY_jyewHwc5i4hyCx83Q&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRaS4Y1JRXL0X80R0ZmfxyudOkEaZS5p8Nv5BmPOpL50iZ1tEGR27b7LMF57azL-i39sq12_X-HnZFKkbDpM_5wf-JPsg)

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