---
title: "isgraph(3): char classification routines - Linux man page"
source: "https://linux.die.net/man/3/isgraph"
---

# isgraph(3) - Linux man page

## Name

isalnum, isalpha, isascii, isblank, iscntrl, isdigit, isgraph, islower, isprint, ispunct, isspace, isupper, isxdigit - character classification routines

## Synopsis

```
#include <ctype.h>

int isalnum(int   c  );
int isalpha(int   c  );
int isascii(int   c  );
int isblank(int   c  );
int iscntrl(int   c  );
int isdigit(int   c  );
int isgraph(int   c  );
int islower(int   c  );
int isprint(int   c  );
int ispunct(int   c  );
int isspace(int   c  );
int isupper(int   c  );
int isxdigit(int   c  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**isascii** ():
: _BSD_SOURCE || _SVID_SOURCE || _XOPEN_SOURCE

**isblank** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWurKvjQ4dY22YzsxtAc7Erkb_Oah9puUMHXVG54tTV7ErXLjqoKDWxJhepdmbNoXw6UzJy2yZ1c-3W4CPVYzeFxp6M4JZbDkHtxU7uAT9yY8Iks6zCkTKmbphBoYv_xg7HaPOqUwsiUlwM4eM7GFWnlCIGJGkSKd_WNJ1CScgULYQXVztybKQ5tTs--FjsaiObmFu80WT5uUaKRcGm4gmYx9kt_2dSTqUXiMF_uV329Mmp3a1HB1q9TBGQ00zboZkKapmg1VwftTD_fVYGhpvyryRj3Jy1_fyPCgYxIqIbum5wvupVmW9yHzIOy0F65cWiC2NWQu99bLIlGaALwxl2uT3ciBMALBL9cvKN78TkfaD-8MY1r-BBVQbN8g64hICvxgE3PddQaKCYsgt4ROj5BxJS9H8BsW8hAKp-p_VKP1uwzuHaCtAVSoe9gnvLDjIN6K8XnSFsVu-NbJXB62aRiJHUTmMkkvHNE6FU9PRYGiYoNKb9gWwPNXxUOcoC8qvuz4ky3WooPUw6t951vCEE2iI3LO9SnB5kxWhjIrM8svIl2IIiNB1-gZ23Lt5vo0jvKHduMurAbwJ3CWBtxxMYi-bSjxfEH4QesfR_99KfeJm0qMHurlSvNZrsJfT6FxoktDFwPX2jHz6jpVHcEZOzxtbixI9nRHLW25068DlCSQLxr6rFVO8DHa1qPc6upKFkcIIjZg4au5btpbwzGdTAvbEHe6PWJJkeyD00Kij7a89LPTucHaGUvO_xy1e5-VnJGM46ud0HMJ6g6eZm8l3ulJAsgz9aASnrc3qvqTh1m2pk5cQ6XuXk3L9Y04d77mvNBc04ud0jN38DC7YX1vePb5K94AoqZr-YtWEPfwKJpkgUZcm_DNUEycBBDBF38xORVpO6gQxqetrHoUqJMHbC3eByjJf0e7IPf8T8obr8qeMigqevhtDO2et_c7woUqlgF4Qs57uDml1y7Ex7IdLMmfucYHFRrgZQE6cBF5offcT1oURN40SHSQq_yml_8C3lXe2rpiTttVeGUKjg8-Q8vNCdzo22g4pfOEmKUSzRoMwfurdyyi6XP_4pW-p7qyh4lFV74zwsZBfVnceoJW67YhSdkkT0rrPDPH-jhKR8rANQAxSJr1DXN8td7rs3nfpmF8IePd2glms15Wa_cr_Fza_Nr_2AeRm22hy4-hbZECSSELiq7TU2X4Sv4gAS507Z3urnRC4U8J-CD9xwWnueYueXcQFNJaiVRe-RLPXHOzzRrOXCmu08vAKPuhwQDDFXsxsxxsuTpsaGCALPgEwF89vTYMF7dfaGOo9zEDxx8QVWtnS2RZml9CaZbTmO0d7yGAR_9-cVoqIuOnWIRfC-hUTyQ_65Md_LjXKJmW8UN2GXJ23_xQtZag35O1CsxNKEa2Ptrv2EWPL6dEUAqragQWG3zP7lWGGP_FJ_LgDFDQy-RBfPnJxD-uq_8RaVGGuwBQJQ_n99_ISEBeX6GzpkkTE5EyhkAYnDcH3qc45DU5WEgqWDSAwxkzQGRd6HAadtOlKlm0AWSe8iJoH_6jZJ26Be8i_GKI4FT5fY1Rbmfd2fd-V30o5RWXgdWSm0b7drvvZVuF6yy2XiYgadWEbb_GjI8o-M7wwexvmdMctWfGayy6vIVKVYELVx7dOTQj1HQy6NBP-4t8jvTf1V81Vm0idSPQfrhyU8rdhbZP6uEKDrPxPbgmLp0b8WbxM9YX5yfKay0suANkCn8JDdrq4QFiIaVHsfUuYdGtcB9AuL-9Nv9MQK_hRJk94V-9f1lgnlH37PUATigOFAbXLfchux9qGGyurVBGUzzWhjq8nOOZew4oVqfozkMflLjwVMEutRrckDjAbKJztpv44Oho3G71Jq-hjDGCkh9YOqWzmpIthHjwj4DwoDEsCDo52-VH99w10OCGSmZZBvAqTdRgFklXFzMSxZIbxFjsStrAk0_l_NUYCpHbf6S1OT6BAnLyXTOYwszPvEvOjsf_wIebUH7p_FFoFY39tlEJ8_9x90zO0HD_6viFywNbnksW_mXxbWu6612gc_L_136OPFQ6hzIzztx_SAG6g-MgRWPPleUF16jRHvOLAmhGDKiyS0mnx0Trv1DcJm73xT8Mb6OrPJxMknvqQd8ItK-zBj5kV3pDYzy3L4lW-ThVbae9cJLMkNnQmogzT_RepMx46eQhMwGGjwb1NLujgm_0kjfFpeFKRebh3-bcGuo4FtOoF7zyaUQkTu1HR6EXyZ-5bnAPsqbLBAqaubXzcrNxcxFDkUv5ADndQPwyM8QUVcejOwf9Nd37d8QDhtHl-9ufwQ_MKlqO4DHEnEHuQz2iWiEgXXQPjRMuOSRsKmmD_JYaQE_U7brU5OPnkOaFHXEYQc55fWEJ3TfxUFQqlgWGq53vjlGfF9TedNXcI1_CjPXY6e8pL0H5Hvte8y8x08iismQXp7S_Xan5FCLX4jnj9XiJGy3U2TclkkIwadLWTgHjDY2n7N8K1ruZ3pcnnHBYjTVdmwRFjsvHVfKoPc5YyhNK3BmAM-Cfkvi-jfDLDN47ruBS3c0lqZ-I3Lzw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRpFutoU0yvr3VEzNTmQWHgsUlbgS-NskX99CEQf0Lxvbf_CW5kXtU_J8d_I5MQtfqW7IZDtkPyxs4uT7_L0IXwiPKZ9Q)

These functions check whether *c* , which must have the value of an *unsigned char* or **EOF** , falls into a certain character class according to the current locale.

**isalnum** ()
: checks for an alphanumeric character; it is equivalent to **(isalpha(** *c* **) || isdigit(** *c* **))** .

**isalpha** ()
: checks for an alphabetic character; in the standard **"C"** locale, it is equivalent to **(isupper(** *c* **) || islower(** *c* **))** . In some locales, there may be additional characters for which **isalpha** () is true-letters which are neither upper case nor lower case.

**isascii** ()
: checks whether *c* is a 7-bit *unsigned char* value that fits into the ASCII character set.

**isblank** ()
: checks for a blank character; that is, a space or a tab.

**iscntrl** ()
: checks for a control character.

**isdigit** ()
: checks for a digit (0 through 9).

**isgraph** ()
: checks for any printable character except space.

**islower** ()
: checks for a lower-case character.

**isprint** ()
: checks for any printable character including space.

**ispunct** ()
: checks for any printable character which is not a space or an alphanumeric character.

**isspace** ()
: checks for white-space characters. In the **"C"** and **"POSIX"** locales, these are: space, form-feed ( **'\f'** ), newline ( **'\n'** ), carriage return ( **'\r'** ), horizontal tab ( **'\t'** ), and vertical tab ( **'\v'** ).

**isupper** ()
: checks for an uppercase letter.

**isxdigit** ()
: checks for a hexadecimal digits, that is, one of **  
  0 1 2 3 4 5 6 7 8 9 a b c d e f A B C D E F** .

## Return Value

The values returned are nonzero if the character *c* falls into the tested class, and a zero value if not.

## Conforming To

C99, 4.3BSD. C89 specifies all of these functions except **isascii** () and **isblank** (). **isascii** () is a BSD extension and is also an SVr4 extension. **isblank** () conforms to POSIX.1-2001 and C99 7.4.1.3. POSIX.1-2008 marks **isascii** () as obsolete, noting that it cannot be used portably in a localized application.

## Notes

The details of what characters belong into which class depend on the current locale. For example, **isupper** () will not recognize an A-umlaut (Ä) as an uppercase letter in the default **C** locale.

## See Also

**[iswalnum](https://linux.die.net/man/3/iswalnum)** (3), **[iswalpha](https://linux.die.net/man/3/iswalpha)** (3), **[iswblank](https://linux.die.net/man/3/iswblank)** (3), **[iswcntrl](https://linux.die.net/man/3/iswcntrl)** (3), **[iswdigit](https://linux.die.net/man/3/iswdigit)** (3), **[iswgraph](https://linux.die.net/man/3/iswgraph)** (3), **[iswlower](https://linux.die.net/man/3/iswlower)** (3), **[iswprint](https://linux.die.net/man/3/iswprint)** (3), **[iswpunct](https://linux.die.net/man/3/iswpunct)** (3), **[iswspace](https://linux.die.net/man/3/iswspace)** (3), **[iswupper](https://linux.die.net/man/3/iswupper)** (3), **[iswxdigit](https://linux.die.net/man/3/iswxdigit)** (3), **[setlocale](https://linux.die.net/man/3/setlocale)** (3), **[toascii](https://linux.die.net/man/3/toascii)** (3), **[tolower](https://linux.die.net/man/3/tolower)** (3), **[toupper](https://linux.die.net/man/3/toupper)** (3), **[ascii](https://linux.die.net/man/7/ascii)** (7), **[locale](https://linux.die.net/man/7/locale)** (7)

## Referenced By

**[vis](https://linux.die.net/man/3/vis)** (3), **[wctype](https://linux.die.net/man/3/wctype)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUb5ujUpeEfKx8Q8VqENbW56ZNeUEGjAV-rjFBGaTnHhyxfM3B51NUVn_kg_swC6TTu6LKeo6MCm_bUxrquAvf3zdOYDutknK5xDkdh-dtCkwJ7g3TOD1D4yy0-RYLY1bnWxQC290ES1Pi1gTg1KQaHU-GwWNOxnPB90fRcIUm9fHlNndfRV56hU_2bPQdPgpoQ4vil6kzHu9Lhe2efqie-EKRLUcnppcSUxI7GUOd4dwGg1AjW2UMSp5xGBcuVlos349PnYFKqKWf0CpRHsnRZvOKphiEcrtXfvyFGPncEyWZoBvd7H-i46aFgzRjFF9umQmrcaPA_uifAePSyiZColxGxTo8sboWrEl8kXffnj89MaU7Fw8jM-JwMCb7_j_6ZEr59BNN4vqCIU1MUcjY1B19pe9fCtxMJVmJVdUZvFOvRrOtjwE9KlN3PKAHNXx9REz92UilyWAd-yahd6OBbsGhdX4osY82LER1EGOjqXchzSsONlw7gs6E9kBJ67BOvdnBu-EjGZtqbsM2-k3j7mrwRiwTu5c8BK5Nd4d9tiGD-hOkRMR3VvTHg4WyCMbkDjXXi3edObzdle7gSj_qp3lI34Lu3OJmc6OlLZu54j6ak3lB4cI15mQUXrxkKp8H9DRiIFADBf7oD4OIZyZfKXN_zyLyncVvRhivZZWl9TJv6MN54qQoBiINuG90_8cXxCgKq-eYwDIAbZ0AkpArfyARG9N1iFl37jHoNOjCuILg-LzDm9JDW_HcfQaUSICdDu3qZvLAztdO3kx-DTLk4rTpguYZo7Tz1jwmjtI3k28HVgSVuqCyLpTCrR7xIPU0qd6BJWVh8HPJFY8x8zJuz5jZp4vsRq6AdQWXQkF9A7sTARZVzM6JpZuiiw4neXQr5T6KVSB_OAqd1IeNDhY-kcO6IzQYxGieQCV-vKx-w1tr72XqdOKuksvABP0_yu9x9bV159ZO5-6HjfiI_7PM9T0I8mtuNAcUrsLzGoc_0F3gGW9LC1F-2-M47JSXk4f7a5FMQ0NXWSrn5s4MiV6BZAv0DR3407bEwkKJqBjZ7CyWoFnn6AVHHlLYzhPp_Z7NM9Zo5cNXYoRtYZ3sm8qACGJ9p5G30eY1kCQ_CCWSqL5Yf1kcUF5Hctj07mwR8aqkglfJYV-Q4DcUUjGnqqWmGhe7PFb7DsVGXNiJSeb_RjdLvfiymo299r4wQBHCruhifqye11IJpd0Ri1HxRdvlfBATgfJ0LtM0tplPV87oXx2PvqlX7yZY5Gkll2oIQTfsYK-g7s4JgpKOUW26--3n94M7GNlqf2ktpFOif8WnQf--W6h9Ez5IYK-J8LHk8JVdnbULTSZXEnD1YkGPem_LsWhoM7Vb2HeAutqSOm52F4y0J3TcG_2LcSH-ClulVHhdT8I7je977AceoRcjQezDHGX_93XyBBm9IJNPUVXkOm87gNsaSGtnodOyk_RFP8GHjFQ1L3RvktxHtAvW_e_0ISOz_MlXtgoZgA0CYYYKVNtdUVlse4OERBPDlVuxGE0MaCczVuOtD93CGO42hS6i4u_UMCQeae73m7zCC3ErA13M3QNfQuv8YmbFEDay65qruGXbJdcCk6iYZOuxb-zzwx8ONqZ5fu0UaUlvp-rzMdlRVpmA4BYMmJBp6Eer6Pf07AgLbE1TvZlUPjVTIY6fnfnYCr9Ef4wBOGWZ0Vxy0hDXNLvpvhD5fO3KYe4AMd4QL1rLraApCQZJq6e-wTAnaKPLlZV_yKMopGo0U0RFScN56PFbCCD2imaP2_GzDl6S7ZsPIBlt0m4apKwozkyYGbaC7wHFZC_3Yyw-Vi9HtXM5lY5BG0GOq3e1qGmKOTbIAFK-4rxpvtCtSB_L28RO3tkT2GIv3gcn60v-KzWV0LAVwDXcRxf7kYEnj-ApQpIvWz2avmZ49BrPZHCve3Fbm9fKOCGRAsAkBSnZ9JMKGFoAqvr1f8peSZdyjhrMCDGtVhnD6JEQzfAcIEanDrXdRdEEJ1IJ0gdrL4t_GSVlkmwfgFMqlpsAj0JqFAIFujgTBcD3c0K4T2VStp50Xyq159qmYwG5iRxs8CkfDEeflRDmzni81ldOsTqhlYdC8b7ff1h8xqxYjByJHlPSjYWdSPY0QR4PVoUD6s45EMP24z0Sx_UBBvTbZheRWJaGnUtiiZGMFsKPaIA2e7KdEdrTDXex_zj2wiEw0254CroPZ76d4wqCayyxX0dtG_9nKJuNtlO-cYu5xBYyVSf1na1YWiBqgs3h6T2roV_5G6uNB0HUXkxa-LPCVlnkvX39Evlnxwmw4InR9I5UNiGzvW3yvRJcoDRgIf0e7QjrNz2wk0Pc_BZ9A9hc84UI0LHsvMb2FyQkfKfNEBi3xc_AmIURr4F0-IkybOX162xMw0A81Lx5r4xI68cgqasv1AgoJscN8ZMRt5pjqGUzMCNoKUYqTvVhmUE6igAxHSWlWhJxIFjA7yNKtjDNVgzDQR5IcjuLKrF48SkEwIfMpJgqSdGzoh2s6WqdnDmV-6r0QfbI3Qfo2mIe-Rcw_leox7oXaeVRjmfEHtDkhu3-aTNqiKgymu-XkhA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTMxbU-n4TZFw_93fSJGTdbCy_WSQ_rr7-6VkEsE4Ths0NQ3KDrbXHTl3phDNH4baCej8RfWB_fXulJB70WrN4EC7Eisg)