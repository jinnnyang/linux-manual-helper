---
title: hfsutils(1) - Linux man page
source: "https://linux.die.net/man/1/hfsutils"
---

# hfsutils(1) - Linux man page

## Name

hfsutils - tools for reading and writing Macintosh HFS volumes

## Synopsis

```
hattrib - change HFS file or directory attributes
hcd - change working HFS directory
hcopy - copy files from or to an HFS volume
hdel - delete both forks of an HFS file
hdir - display an HFS directory in long format
hformat - create a new HFS filesystem and make it current
hls - list files in an HFS directory
hmkdir - create a new HFS directory
hmount - introduce a new HFS volume and make it current
hpwd - print the full path to the current HFS working directory
hrename - rename or move an HFS file or directory
hrmdir - remove an empty HFS directory
humount - remove an HFS volume from the list of known volumes
hvol - display or change the current HFS volume

hfssh - Tcl interpreter with HFS extensions

hfs - shell for manipulating HFS volumes
xhfs - graphical interface for manipulating HFS volumes
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX8HuqY2Zrc9fdvB7SGQUHhVNScbOcYAah8VU6PVwLB4Ky41xk1K5wMibyobGybje88Vfoohxv7Oe-RjKtiHqyLuH_qYMMmBPCYaoiKToIQh8lSuwQ-wf9BdxsUfSs_ysGygfTEDzSTN2X2PZBQnfrW17Vp8TSCqRrUBsGYXpKcMs7O2YidHXaELATcJIWDyPIJn_fm6TS8rm2KmLQzyOn5h1wSYQtkJugEgZdFAK-9aohXEGsZ6j8RUWJhd8myAa8d_3aj04KR_nh6z1mQrZuYqa-EGXNzBPNWhKN8I3oEXMsGFnVHlMHFnCaz8OEJ2ATSGyN1rogvq7PNHruSf2NPV6h8v9xgjgMW2-n32cPj9GBRc86gQLFJL7kS1Nj_MmV-vQI1jbV0uwewLH0fWiwCui9Ku-4z7gyVjT4eh59pyVbDrrQ-cvpc2FrQ6CvOuQiBOmTYL4R7QulGzD1OlfmZOW6JIetc7evxjuXM93AKFvdWNMm3wvowNxoBjOzEL3sVsg2LsF18nyoFcK4hL64on3eWpeIvUilosT6E86mfWYv5hOQRKGFUwl7wNTqm7pN_nfPW6JP4zxoIBleh074eDvi4Q2q0nv4EstbQOgcEKA4LEwPGhAXZhLJUl1XKODkBlWzu276Rb3cNl9z56XEErxMbk7CJzuOqZEE-OHOLHFzYx4iban6biAAi1rzlxwks7fTmWN3Z1UVVkldCArvv_78l_3jAMUFd_LtC7LNMh8tBAauPDTJibjXtBajpLAsEbSCr9F1LU5RJnAwTMcUitfHDanURxf9i6i2M-6vS-pLyXoXETmsArslYPR_Rr856bNcEliBaVUCG13kdgM1qMbM2sp4h-4Gy6MqkGUY1qtJasEfLyyjrKMq1pQED2aj4R5_Vb7tQPjM_X1bA4QotTzvmBxkPT-Sp_tGpG87tSZCFjqkGorHjauMLxXmSTIzPHNgwR2uOQO82WGIoB6j-P0PCxBR482EJLidb2W67LUQZO-YUniPXmeNaZ4CxzYnxWjW2t02892ZoeX6MGQJIMsJ1k1-HpZnh311FJEL-mYwbh0ROQajBCExzS7Tz5pCnYIoeJfxqFqmBaZv0KjF3VJeZKMuevR9VMvrmkBLawOAdLwtAifJ22ekKL3xVgHmQaWA8UboUmhDWOM8aNfhvf5aA0ShfukH1rq-UfWGEO2zf9srO-hk3Qw1tdMEuUaSa-57ptvEYVurUYcChq9T2o_QtFW54mGJt3U3w9KMsAUerFVClV37n9meTdpNK-0SGKmGvOnlVrocmLtOD1hj18fexuQiR6sSfZSgX30tS6-IrM_wfiCN_zxn-NcSLNP1S1oLwbuT6MqiKFGoB9coB_bFbSFhw3swCyoXD7ez6RRfEJ2jNsi0WNx5FjUzDDljq0lN10d2HtFs9AQ9gRvMgI4u3Z2rVTXUN6Y5iusRw_2Hud9sEOe-TZastREBHJkRUVZ57s_oVHsv6bRZ6tsl8jbuovxISKOO2tEDOFJrwkg5b4KTrJQZYxkwWm426EHt-BVdMDDAVrW6HxjH4-CyzQXfXDMBq3hC1VRUHMOZJSMUgDFOrOVIE3Yn6mO9rWzvI62gVOqs712R5Oy6YjJ5sJCZZrOvrLklUiVDYtcSrpTaiEgyBv9gAzCd6VdfpeqoKdZTo1Q7IJN-nzbrnWihmp6IzqzAqKS5UsMV9cNRkV4KB_0adSnL9H6amLDWXuEy2m9Q5X76QmWsSJELi6L--ILz9G7W_3r2g4rLp8farJcXIOArzP-u5bdmkIIY2XqenmkSeZa74Z-7ZsMcvL4u4jpHKc_H87eX9lwZkB5YhFzWJihtXlqq1dWJf9we1NhUXyRHuda-uOmaoUOFFZZ0dnjKB_9tivY5mqsKJOW7oAnOjlALIYuPG6_2_fiNtVFhEaR6pKQlfgbwxT0A7Jnp9Ir0ItrkDkdY_TGnxBVY-PbAEW-Ys0Mvjjk8t0-GaNH50b0Y6nHEI3J0lw5deh79xg97LeNgOcfaob4JHOmB2eGkNEjgTQ2pE53RcohGWdm_nVWkjJWkWBOqN7EkqJgk-lx82R3oS9fhi7lT0_-RGViDiH-kvWtLzS51RvSHTfxIqcn7RxvVFruuFWQ7LetFDvRXxns766-k_YqYQIFUgiCAtuLNXHU1QzS3QWcEcPBNq_l-Vyv7UzXz7a1zA_rVzDom8Xd4w9OXLTkbu5cbFUWC_W22HNG4qiuVubPksu5B32cvq16Z5i3GWMwjwWXvbZDM4W0BwQWOpV65GQpzH8hJzrBECrnGFX8QjuV5Du_gCbmpGFvBnPZmxVMP8wsx-swF75VdwaVG7HzI_3__PlxUBWdnhBdErfqWPGMzLRZkBKbot1HvT3PwBE6Ubartx5eQoN9zuvEx1z5fniAXIGYngQ4hvlOrDbm4g5Jjl_nOdotDMdbP394pEHqnHsPUm2mElyhNRjQ&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS45bxz67XSEnayvMimnoTW7OgoQbgOPa6if_rMexr9OrtVppmx4DyDl6hLIQRm1AMqwkjGRg9CzxLsjvWs04rN7lkZLQ) **hfsutils** is a collection of tools and programs for accessing Macintosh HFS-formatted volumes. See the accompanying man page for each program above for more information.

## Notes

These utilities can manipulate HFS volumes on nearly any medium. A UNIX path is initially specified to **hmount** or **hformat** which gives the location of the volume. This path can be a block device -- corresponding to, for example, a floppy disk, CD-ROM, SCSI disk, or other device -- or it can be a regular file containing an image of any of the above.

The medium specified by the UNIX path may or may not contain an Apple partition map. If partitioned, it is possible for more than one HFS volume to be present on the medium. In this case, a partition number must also be given which selects the desired partition. This number refers to the *n* th ordinal HFS partition on the volume. (Other, non-HFS partitions are ignored.) Partition number **0** refers to the entire medium, disregarding the partition map, if any.

HFS pathnames consist of colon-separated components. Unlike UNIX pathnames, an HFS path which begins with a colon (e.g. :Foo:Bar) is a *relative* path, and one which does not (e.g. Foo:Bar) is an *absolute* path. As sole exception to this rule, a path not containing any colons is assumed to be relative.

Absolute pathnames always begin with the name of the volume itself. Any occurrence of two or more consecutive colons in a path causes resolution of the path to ascend into parent directories.

Most of the command-line programs support HFS filename globbing. The following forms of globbing are supported:

*****
: matches zero or more characters.

**?**
: matches exactly one character.

**[** ... **]**
: matches any single character enclosed within the brackets. A character range may be specified by using a hypen (-). Note that matches are not case sensitive.

**{** ... **,** ... **}**
: expands into the Cartesian product of each specified substring.

**\\**
: causes the following character to be matched literally.

Note that since globbing is performed by each HFS command rather than by the UNIX shell (which knows nothing about HFS volumes), care should always be taken to protect pathnames from the shell by using an appropriate quoting technique. Typically it is best to surround HFS pathnames containing glob characters with single quotes (').

Time stamps on HFS volumes are interpreted as being relative to the current time zone. This means that modification dates on HFS volumes written in another time zone may appear to be off by some number of hours.

Hardware limitations prevent some systems from reading or writing native Macintosh 800K floppy disks; only high-density 1440K disks can be used on these systems.

The obsolete MFS volume format is not supported by this software.

## See Also

***[hattrib](https://linux.die.net/man/1/hattrib)** (1)* , ***[hcd](https://linux.die.net/man/1/hcd)** (1)* , ***[hcopy](https://linux.die.net/man/1/hcopy)** (1)* , ***[hdel](https://linux.die.net/man/1/hdel)** (1)* , ***[hdir](https://linux.die.net/man/1/hdir)** (1)* , ***[hformat](https://linux.die.net/man/1/hformat)** (1)* , ***[hls](https://linux.die.net/man/1/hls)** (1)* , ***[hmkdir](https://linux.die.net/man/1/hmkdir)** (1)* , ***[hmount](https://linux.die.net/man/1/hmount)** (1)* , ***[hpwd](https://linux.die.net/man/1/hpwd)** (1)* , ***[hrename](https://linux.die.net/man/1/hrename)** (1)* , ***[hrmdir](https://linux.die.net/man/1/hrmdir)** (1)* , ***[hvol](https://linux.die.net/man/1/hvol)** (1)* , ***[hfs](https://linux.die.net/man/1/hfs)** (1)* , ***[xhfs](https://linux.die.net/man/1/xhfs)** (1)*

## Author

Robert Leslie <[rob@mars.org](mailto:rob@mars.org)>

## Referenced By

**[hfssh](https://linux.die.net/man/1/hfssh)** (1), **[humount](https://linux.die.net/man/1/humount)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX1xmPyBDnNxPSba0UqaurcfNjOeGJsERg5fdqk49ZkCe2YM1RGMqA2_uNerekluBSu8GQQdlHl37jcZFkAshZoY8aNucQo63ZaXqb4pxCvgxMMmMUairTRYPaEZrK3e43alFl5tv4WEplcXpgWCAq1StQMu67WQFyayI2Lrbrv7zk1bXbtl3kva_e20PLSp33VAuSudFFPbDVfKxghD8lA1DhsmBlA2zrtKHXPb9XjxOWfgd4MvYmD1P2EfiAmGMz3s1lMUtjS91522j0bbHLP1FWpg4ePy2QW9MOCD_PBIX8U8FOhDyC8_b_CfWdKwH48-X47WX-jLEpglKQDW8DeW6R7Cys8GyxW7hZ8tg0Q5hAxMWx99ImgNflp980IxQniYf1agsUz1mwF2Ac6rjJfhYElGjmTgGb9D7jsKYGJMHq2qR0WTerdKiLUJZMV7Zul5z8Raut3fNO8iDNiJkKFGA-wKBFjaMpJnjMghq880Mg5xyEOWwmGVSH25K2D4Qu0TnvJPdALbdxHFP7rwf-dj1XDGD-Yz_sOMjdOQBgt8cmQEGAYusdwFBIREgtY1di3ySSvnNE3AxWfdsPRvFOYvIcFxSUmwv64paqLxHjgD8a8IXtxGfMiJD5O9zTAyeQVbGrSWBxIKFwOHKA4sPq5Ld-W9lSXvTGN99hDBBHvsPux7HVvllBslxurCZLWTW7q2YdWHtFua25hs0cqnJLgXL2IbWI0MUuEH3XkfGCBhkHpsjTaKiq4QXk_mrWVIHj5ypc4ZqMHpITCu0AzGXtpn5khPs6ohBzj_Lmx3dXz8oxzUTiPP3FCnQWjTeOPzXnbShLV2e6yITudZiwqEmK4yd5g3ZN4C72g98Vaixzosto0taVavoADbcLOkb-SASwpMgeYqzaNagzBtny_yxcmBGTMT39hpPfV3XGAsKnpaI4bA6jIKje0em-YENWBwXh39W4Zt6Np-Y3_6HEtugreNA1CCBdW3jWTkFHoZsD758kRFyH7GTcTOjbGsH64O7tVhBlmxml1atrVdBHvrzVUleFIEwnstiNw1V9iJdCCY8L9auGCVoE6FTqzTXGgCSttmWV83PS87TizIRxP8V8k-cZqiy1WzbEt-dYOxcQ3yVRyy9D2mvgA3sOgnlfqOwOTZrDZIwVHSFtOcYlas8naGsA5-w_Q6M4ZNcx-bzgUpCRTIXGzNRS7iofyXZSFUUVCMKMVWerlZ0akyUUNUpFNm1jtKNMlPEukun2DHSiiUKgmwVzW32y-H1pH_sjt3xGmZR6VyZA0S9jX88xfCXCW4Jp9P-Ls7omHLDJDxY813RRG10h7oHLf-UlSRJBhgTfH3mRfXh9Zczh98eJA98zsij6kHffji_vqViQCyhMN4t-zCK_wH0UJuLaz-t-qRV2ONnniXW0yfMfdX7ouwavjBPDotMDes7B1iczmwrW_-e5jqM7tGW2GimGVg9hJt2zy0BGYuLQDJQcjeK3SZzX6ej_SK2m4UBb3RA0mlf_4srrjsMxPlg6E8BH2m1XLS-PcWoGjR3SlgISFoFRqemKJYxx7Q6cvn2vapDoPcKtLau56YYpLdVIuTz-IqMY_vPUjDPZWQCrbOi8_hLGWetDojYEJ-Y6XGFZHRcVV8JOuvwqBeHO3vWruMvLi_OjnIQrSVeZ0iDlBcZS395LCwmWgna7hJJMHORitBthcXxYykI3acVbJ2eSNEXnrjBUrCYNrBmblzflC_k_9wJX22GMJNNz5knZjoFGKiSe87h2jmi7Tlk6-bYIqi6S-3HHRbZMfExdGUdCAi9VbabVPgojDbJBST2dDbZZecw3Z8Ke-ej58Q84it07Qj1zur7KM19uSrqBq4-6qdxnhmvv0MWk_eaYa8SHhEm2Z9uxWRGvmFm34JuWJcWBejmRdIAcL6JqkzWcqztm4UI7BwVzQMD0Vhn5mMKsXgvDyEGAJmJQSZ7Gzw7028ob3m48JUFPC_qXUlB0nmomJi435xokCORL7vdoKgg0nVU77X9zMmHicG7rQrSfmuUEQwT03z02grkt6nwm18QptcOMZFPFc1J-pONxkrU-yK2S5NUyCdNmrH5-Tq0xYLgPz-eyA-NlNVEN2vmbN0qL0MM2TmYVBh82p5CDpks-aeTJpI4aIr1aKqIv-sFlIcT7lbUQXienLzq17ydQaVbBiJuQvtYy6f8LJM9SjvPq0s8ly3kAwYua_bpWC5_mHZGTWUDHU0hWEcNR3DqaVhtPEfn9SA7UIkV4ON_XY6k4NeW6xwnMPircpuNZv4cUS6ToA0BLr1GjBg9boEdCPeXXS13TJn7dD-O8jQtbu_dJAvan9xVql9Y1xtT7Nmb2VeDM9HmOSsJMKC6YeDBulj2x5a5QGkIfh5ZalR9mzMCk3Q-IlfxrCpzFLU8K4vW_IYLHPZ58kihEviAcg7vnxVPOhOrbp-hMLHm7f6GNlpFxVSc04&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQxv3rgpx4danIO7fE_lIFb0Rdia8PLSrVkwd18JyzZmFrWKmdhrX5tA9trNi_FnHLFv2PWwMhIKELSGj-tfViUAo1vgA)