---
title: xtensa-linux-gnu-strings(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-strings"
---

# xtensa-linux-gnu-strings(1) - Linux man page

## Name

strings - print the strings of printable characters in files.

## Synopsis

strings [ **-afovV** ] [ **-** *min-len* ] [ **-n** *min-len* ] [ **--bytes=** *min-len* ] [ **-t** *radix* ] [ **--radix=** *radix* ] [ **-e** *encoding* ] [ **--encoding=** *encoding* ] [ **-** ] [ **--all** ] [ **--print-file-name** ] [ **-T** *bfdname* ] [ **--target=** *bfdname* ] [ **--help** ] [ **--version** ] *file* ...

## Description

For each *file* given, GNU **strings** prints the printable character sequences that are at least 4 characters long (or the number given with the options below) and are followed by an unprintable character. By default, it only prints the strings from the initialized and loaded sections of object files; for other types of files, it prints the strings from the whole file.

**strings** is mainly useful for determining the contents of non-text files.

## Options

**-a**
**--all**
**-**

Do not scan only the initialized and loaded sections of object files; scan the whole files.

**-f**
**--print-file-name**
: Print the name of the file before each string.

**--help**
: Print a summary of the program usage on the standard output and exit.

**-** *min-len*
**-n** *min-len*
**--bytes=** *min-len*
: Print sequences of characters that are at least *min-len* characters long, instead of the default 4.

**-o**

Like **-t o** . Some other versions of **strings** have **-o** act like **-t d** instead. Since we can not be compatible with both ways, we simply chose one.
**-t** *radix*
**--radix=** *radix*
: Print the offset within the file before each string. The single character argument specifies the radix of the offset--- **o** for octal, **x** for hexadecimal, or **d** for decimal.

**-e** *encoding*
**--encoding=** *encoding*
: Select the character encoding of the strings that are to be found. Possible values for *encoding* are: **s** = single-7-bit-byte characters ( ASCII , ISO 8859, etc., default), **S** = single-8-bit-byte characters, **b** = 16-bit bigendian, **l** = 16-bit littleendian, **B** = 32-bit bigendian, **L** = 32-bit littleendian. Useful for finding wide character strings. ( **l** and **b** apply to, for example, Unicode UTF-16/UCS-2 encodings).

**-T** *bfdname*
**--target=** *bfdname*
: Specify an object code format other than your system's default format.

**-v**

**-V**
**--version**
: Print the program version number on the standard output and exit.

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

**[ar](https://linux.die.net/man/1/ar)** (1), **[nm](https://linux.die.net/man/1/nm)** (1), **[objdump](https://linux.die.net/man/1/objdump)** (1), **[ranlib](https://linux.die.net/man/1/ranlib)** (1), **[readelf](https://linux.die.net/man/1/readelf)** (1) and the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVyugdoe_k50RUswN7FUFb7Wiexueajqk5dvKJoVYuYXr0Cr7JHbC5QpDF2kmdMFJbIdn4jus_pA9c8wCdBetpEESJJnUOPA11PgWpglxSdw6GZg4iSyDV3PaMKrkAoHUPbvBiHpVsRJj3mAlgdltpHBQxqh2zP88ShpONmO_yvLQ-5_Ly42h_IYEiqAQ2xnk0ou_9PE3w9UaxSjV_Y2Uyh-lKWGrXk8qIKk8UmlwpAqX9miU_dzbKMzhKuFMZY36PjbRmNDjWT9QESa8T3a6nDQ25SUnErV7xWA5n4qHli1qaOr8coN6nuoYZbQ99aXhZfnLQJIYIftn3t2Ewe_Kck1x20YySI7ZBq6c8SNzh6UGdFEIXSnf-BgkKSUs8ZaZUGOzJME1CuMHMNsNZ0A363m6jqzryYj7y6pTbOAK_PK_ts-3lwAm9eDMFBycSqJA_13koE3SSn02CEXkJy-lIDDmR6KCUYuRR_Sm9v3AZeoG54Jb-AUBkUnK90MLJ2fP_UOgnDuKbfTXT8935jRzae5MXcCj-htlCI0Mdq-MGk55NJjRQu-i7_RLaiSKqsOTQ4ZSnT8VuiKiRFaKvVgW3OWWfeVyr7plX4wdhVhmxmzBZfJ8zWukwRmPLhR_Qw7ppllaIfJcZnoiQGM6SW6TL0XWnnIo1MThz9XuihkGSfCDOyH4-N-JMEy85SdcUiWUQAO7ofaLj_o4KBAO9AplqHg0v7CwRC4hQZNgrVKXynRWwE5oy7jADE6XV3peSVceqp6CzkJ2GHL4tpwlPn440GttmBappgEDMtQMPlQIgQ4upJcuVqzBTBb5T6OcebzVxf7RJhxlEqLXDm8Zj_JaVP8-WmUiqCrM2ozW6rWPdZnjjF6EdNDLovZoXVQqM-AVqWc9JD7KRoWpjhtHce9EFJG_0flNRZFlJVW9McblCOKBXKF9YDArqfWvQ4bsDAxBrrqEooPH9yYbvk05XqfkkMMleTx6ozE4ZStYc7B5bTrnUmUpBplBs7qZ2HCUV4YrImIh2CvLiuQaL_3hsJyIux1ZWd10qM_kUaCU5Vgqw-3oxUSP-Ltt9ThSHbb8antAiJ7BDBB_VpbvE90dNjZ5gNt-A4j5G3BAJJVetrDhnvaVYptCWDJvxa38y-psbU74Axpbu8A3tHWdglzxfr6EZOXpsTUxuRLrjxEG-KeVIhkqBBagIk1b5EWsWJZTiBV68XS8w_Fe8JsB0CBwGYPgQ6AxSNSZn_hVz83DWxZhRva1ZxAurSsQ9Nt2HaE9VFkdykXQfhv6waMQjlZTCekys9O7ZR9ZAqkyAEu7FHwij4jRbylDnCmKv09bi3jRUvlyBUw4tQzRFscZwBxjlpHuIwsm4LIIDqZCoI5AZSskKhRq_GMmpKTtwCgjeNQPBpBScs9N6O_kWMdghAPIZgmzC7tU6FU2S-mVAPE1q0fLaJrkqTFPL1bjGmE4DazzSCZZXobEDgLa8mBO9vc-WfSKVhVLD5880-A7Sk9KJAJXiskJHqL1w0Unb3utlH3FKp7z6_NCeNfsLMorJuRqhsnwbf0nV6eAVcgSvlpq22SLSBUh-PgnMvCfWDt0wpBGOtdwW9S485dDKFxxJ9XW98cr9r3tnNQbWPkwSV80E8OOv2cDNxpVLRZjo_-_Wp3hOl396IWgwq4CLVUdHNvsXv_cy8CK2fdRK3N4yw0agryzhP5H-M4w-xhae_UgXKHFnc34-zWm-zoWZmEvMgtmu6fE4LZKAHsbdSOc0MfJA-wK6Cx-tlJT3MjbyE4Rqb2s8-gRtYgTF0hdKb3MCsFJ01OCSSS9ncm7fd5JrAVGBy4d1icdKdS_ymce775XYmyNy8Qa8jxU_xQw5hgaJL9diGscDgpTd8-JTofg-aG--jDInGfwWpHGhhJ62CFqb1CxCSP_Hl1qIZKvSCYhZoXwmaS4ZB7ilobx8juhG6ifCZOh29YmRjpIi15BItaaUF95-MyWMbZv-rIbMaUWciZP6kbuXYe5XZMjWur28khqzndHKSwlrOOvAMcuTZeYRDjKPzk1eUfp7w7TOc18U1usVW0zPA1Geb5Qb5xU0OWhu0U1dUxtpKT2s58xg48FQ_EQXY9uEF6Sxrfk7Va7medilgMUGptXXOMAk42s554gDCe1WBulQkDDClt_42GIzpnoXO3fgJzYPVsyQjPDDRI-6RptmCoEB5kaOiWS8Wj-MeLc6w5tb6KeGigDV06wB6kzFDT0zv6UDFFo7Xy68KsOSjSsLa9yYl75UrZ85JYLjF1VLaZV5pwCJEst1tnnT__cPbcC712kfrENN5vKI_NmN9A2D1zDm2yYvrqSLx-zp-Ym3s29Hzqx4gAIL5QQPjZw32ExK_fq8gKEGx8AEm0zJeRkVZLH65dcrtRWqEhd8evOaidpvmkBhM_Y-MSIUyfKWxp3_V3dpgS3jIEDlnfbfEm2he5Fd16-FsF-GxTnuL30b74uG_ncdEPPIGLu5AJTtqJcOYHl7JTuGxICljth0h&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRklscMsk2LRfxYRXbPVILJKa3luPKR6xyJ5k_yeOkLZ13KE6xTpaHrQTfZUYORRV64HR4qwKVa7voGvZkW7II0ksFpoQ)