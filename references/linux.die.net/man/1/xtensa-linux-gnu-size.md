---
title: xtensa-linux-gnu-size(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-size"
---

# xtensa-linux-gnu-size(1) - Linux man page

## Name

size - list section sizes and total size.

## Synopsis

size [ **-A** | **-B** | **--format=** *compatibility* ] [ **--help** ] [ **-d** | **-o** | **-x** | **--radix=** *number* ] [ **--common** ] [ **-t** | **--totals** ] [ **--target=** *bfdname* ] [ **-V** | **--version** ] [ *objfile* ...]

## Description

The GNU **size** utility lists the section sizes---and the total size---for each of the object or archive files *objfile* in its argument list. By default, one line of output is generated for each object file or each module in an archive.

*objfile* ... are the object files to be examined. If none are specified, the file "a.out" will be used.

## Options

The command line options have the following meanings:

**-A**

**-B**
**--format=** *compatibility*
: 
  Using one of these options, you can choose whether the output from GNU **size** resembles output from System V **size** (using **-A** , or **--format=sysv** ), or Berkeley **size** (using **-B** , or **--format=berkeley** ). The default is the one-line format similar to Berkeley's.
  
  Here is an example of the Berkeley (default) format of output from **size** :
  
  ```
  $ size --format=Berkeley ranlib size
  text    data    bss     dec     hex     filename
  294880  81920   11592   388392  5ed28   ranlib
  294880  81920   11888   388688  5ee50   size
  ```
  
  This is the same data, but displayed closer to System V conventions:
  
  ```
  $ size --format=SysV ranlib size
  ranlib  :
  section         size         addr
  .text         294880         8192
  .data          81920       303104
  .bss           11592       385024
  Total         388392
  
  size  :
  section         size         addr
  .text         294880         8192
  .data          81920       303104
  .bss           11888       385024
  Total         388688
  ```

**--help**
: Show a summary of acceptable arguments and options.

**-d**

**-o**

**-x**
**--radix=** *number*
: Using one of these options, you can control whether the size of each section is given in decimal ( **-d** , or **--radix=10** ); octal ( **-o** , or **--radix=8** ); or hexadecimal ( **-x** , or **--radix=16** ). In **--radix=** *number* , only the three values (8, 10, 16) are supported. The total size is always given in two radices; decimal and hexadecimal for **-d** or **-x** output, or octal and hexadecimal if you're using **-o** .

**--common**
: Print total size of common symbols in each file. When using Berkeley format these are included in the bss size.

**-t**
**--totals**
: Show totals of all objects listed (Berkeley format listing mode only).

**--target=** *bfdname*
: Specify that the object-code format for *objfile* is *bfdname* . This option may not be necessary; **size** can automatically recognize many formats.

**-V**
**--version**
: Display the version number of **size** .

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

**[ar](https://linux.die.net/man/1/ar)** (1), **[objdump](https://linux.die.net/man/1/objdump)** (1), **[readelf](https://linux.die.net/man/1/readelf)** (1), and the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVkVi3SM14Uc9mZGMDrN6huGTdhtketSckTIqMBktHn_wv5LDPWaWUHHknU8RjfbEnMdfk0bRhUPNCG3GLMofDAZdhA5nMphwrEmfZ_nBBe1wfWuvtWKORccFGEGBpCOJE5iAHFuvVL2QBksi85hYEeXuye9mrnDkX5r4j_1SCdjoYN0TYz8ClE756aRdJ-IzH8ji0tqideGu-DyYXgq1ACZuSGE5n5jw41vHwzgAYhydXYUYgQgknOa0nxhneoUTNgrGLqj2CYY9GSUoe5ks60XDqE_fR3mTYI4LaotGJdb9kvNxd_dVIe170tWRwz2MfTKGEz_c8l0YFfpWhf3kn7U49H83KsDJQmZx8AlEGrK527bAfoEfpfvT_6M4c2SBhDyiC7X8peHVjCFIfHoyg5hEW4pnk6YhVOGColjkgLhfmlee2KGx9mKPHAecnyYjEeHVWIf3I8YOMAK1bPt1V-2E7K1I0o38J6qCO_e28wmmEFRcdt_MUYYUWEEYpdr_1WC1zGyBdHy7SDP8tscWT02M6eHI-ewXLu0CpM6koIpjiVM3O77TdHTdS45w2eEcNF8lJNZl8f5ruTv94NIsDeitQiQ7v7inEcLPvvk2q2ejJywm415qHaM8vXikNhGPmdGJeGuLrAp5gSF2X6qzr0wOOSxcldzKJ-h1mlY3WVq1fJxmtXYI0USoZoJKEJeUpLw_cNqLi13gg_5oY30HgqVXBOzO4I-jjDzjGP02WBjDtAswLAm6Fg8qWdFs744K9lTEfuiGXc73ayhFOxGyluqAEa247s1qKN8nSD8ZXQIHZh-CwrExjxLicc12owHF77GTgUyFRb1sRwCg9TYu54-IqovVGk5WEr_Fc5e3-8G80O2D9yl4KqKQaG2rt9DKrHvu9Qqj4FcgFgvRRn0-ZTjSckWIjAcBuzEL_6PWb9teuAln_XB_QaL-DheJnJuWRyX8ZSwNagWaxoMnl_hkezfh4ry17xUBA6QkAZL3DeKcv5LDC1oV01OiQduJXUR6dV81oiTI4wWjXEUev8WQ3ncYjDyxXBMWpVOX-hvv0CArkHhua8AwHvw4rcfyImOtVMGKXMX9uuoOM0BCurWScAS2-paD5R1xpsXYkCVDYb5oYzyrdNlVP3R7HxU1u7JiRq74QfVWEjYTiHQED3Dl6WXrXNA-fW6n-HaHrdeLjodVltzqcz95raxTpLt8-77wEfjT53nBMUJxVSgZtVMS7czT07IoltjbbdnJrs0uc0jM28dOG59ksDL98E4o7w9LmonaryZMoWqGE3yCD9Z3QB8gddVbpSEVHC_Djv0J-3aTCJ-dIgk-hwkivfrv7xYxxjBESW8LbLis7ojDOTmGs6VymE-oVQUZHnUQlClYLtxQENLkEuQmAQsn0nHGyDl72OpGm7sAeM-E-3_Yx4JMuoiy-kC1-klpITHXGOTQkU8OQGQH6FEUbh5C7_JK7GnuqveUcqOIxZvgosQDbni1o3M43TFHGvJlO4N-1T8yyyVfm0cED_xktgPL4hjEZ32u8TbrddAf9JKirmT0rmQ4uEt-txYjqkKyd7JSmFGbRxlFt5F27TSiwqocNoLL7OTaOuvK_upufF-AC829xo9wFn2_mRM2Ju8YCtCcWMVzmrY1D1Kw9Y0KY3HNcrIeyfAng96fc1ApOSJJsWR-qCeP-EfJ3ZinUjPAUduCm5v0o6vtooOS2hqV5K7DlW3IOY4x_n-ZjgFs6Pw5ffCO3xoLQwxk_yXe84k2Lj5t60Fdq9JkefJoS_CouJIl8-1m_8xvmJvguEWP02s8uSIQ8YxZ1iC_dh0GEQ2qT7mjoviu8x2Pe7jVapuhybkyCYgPneASNHv-uN1UVVso_gCeLGPfZUAziRDtKWc1kqEDB2jBOoxzCeeVfSDo5-5md8BqFic6HBxcfFwCYlpNoZhtuhBipxpAfCeypuVbBT1qOJsbyFYpi41dSy_uLXh9lHfC-xfHTy3_a0m3WAKYrMCOoLtLFZ3pEGugWuIOtLtd2ruaZVMOSvF4q-b6zXy7mmv58Qvdk_i9myG_F52gBs3ookomEgx0Wf792kRLhikhgS6OBxmT4c54b96fD1sA67D63uCL3gq8eJ_UqyfFS_Dttf5_1JBcNw3r4bPYdbHUtT4F2qtMVSPi5iiCK3g6HZWnbRP-cv5WK6-Pp1Stm1VANdvK2FWS0Pg10LrVRIkruyRKbrJk2WnneZwmdZuVtJVG77RPNIU6_SWr0eLbfdCSwjVbUkXVcHuq0xRSfolKWc5nmraFjl3ta36PhmFXeK2cGeigKHu3REjnFn8k3KZ5bTdNr_7DlaQfYeDHovgl3aSSyxy4FVgYCpUga7t0z4s77w9TZjxklLp_HHLcgO3ASdCr38Epg4dfNKfqX6Ql0jA_JDFXIU6rf9paSqMmMmg_JxkCZMbBbaVrWdmSI3vI8vhMkC_f5ZjbaDFxqoXnZ0ict499eTyoRrpRlBU0673SYw3f_7bW37YsRVDTMlDmGi&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSWZ2cN-8ZHphSChv5Sl9XxgyHMdy8jJplnt-jfhJhcwNtXRSnE4BOh96cwuiHP82b5J1wR0AO_v58WyjuwDCCQV8T8eQ)