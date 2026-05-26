---
title: pmcpp(1) - Linux man page
source: "https://linux.die.net/man/1/pmcpp"
---

# pmcpp(1) - Linux man page

## Name

**pmcpp** - simple preprocessor for the Performance Co-Pilot

## Synopsis

**pmcpp** [ **-D** *name* [= *value* ] ...] [ *infile* ]

## Description

**pmcpp** provides a very simple pre-processor for manipulating Performance Metric Name Space (PMNS) files for the Performance Co-Pilot (PCP). It is most commonly used internally to process the PMNS **file** (s) after **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3) or **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3) is called.

Input lines are read from *infile* (or standard input if *infile* is not specified), processed and written to standard output.

All C-style comments of the form /* ... */ are stripped from the input stream.

There are no predefined macros for **pmcpp** although macros may be defined on the command line using the **-D** option, where *name* and *value* must follow the same rules as described below for the **#define** directive.

**pmcpp** accepts the following directives in the input stream (like **[cpp](https://linux.die.net/man/1/cpp)** (1)):

*

**#include "** *filename* **"**
: or **  
  #include <** *filename* **>**  
  In either case the directory search path for *filename* tries *filename* first, then the directory for the command line *infile* (if any), followed by the **$PCP_VAR_DIR/pmns** directory. **#include** directives may be nested, up to a maximum depth of 5.

*

**#define** *name value*
: Defines a value for the macro *name* which must be a valid C-style name, so leading alphabetic or ''_'' followed by zero or more alphanumerics or ''_''. *value* is optional (and defaults to an empty value) but when present it may **not** contain white space and quoting or escaping is **not** supported.

*

**#undef** *name*
: Removes the macro definition, if any, for *name* .

*

**#ifdef** *name*
: ... **  
  #endif**  
  or **  
  #ifndef** *name*  
  ... **  
  #endif**  
  The enclosing lines will be stripped or included, depending if the macro *name* is defined or not.

Macro substitution is achieved by breaking the input stream into words separated by white space or one of the characters ''.'' or '':'' - this matches the syntax of the PMNS, see **[pmns](https://linux.die.net/man/4/pmns)** (4). Each word is checked and if it matches a macro name, the word is replaced by the macro value, otherwise the word is unchanged.

There is generally one output line for each input line, although the line may be empty if the text has been stripped due to the handling of comments or conditional directives. When there is a change in the input stream, an additional output line is generated of the form:
: # line "name"

to indicate the *following* line of output corresponds to line number *line* of the input file *name* .

Important **[cpp](https://linux.die.net/man/1/cpp)** (1) features that are **not** supported by **pmcpp** include:
*

**#if** *expr*
: ... **  
  #endif**

*

Nested use of **#ifdef** or **#ifndef** .

*

**#else** within an **#ifdef** or **#ifndef** .

*

Stripping C++ style comments, as in // comment

*

Error recovery - the first error encountered by **pmcpp** will be fatal.

*

**[cpp](https://linux.die.net/man/1/cpp)** (1) command line options like **-U , -P** and **-I** .

## Pcp Environment

Environment variables with the prefix **PCP_** are used to parameterize the file and directory names used by PCP. On each installation, the file */etc/pcp.conf* contains the local values for these variables. The **$PCP_CONF** variable may be used to specify an alternative configuration file, as described in **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4).

## See Also

**[cpp](https://linux.die.net/man/1/cpp)** (1), **[pmloadasciinamespace](https://linux.die.net/man/3/pmloadasciinamespace)** (3), **[pmloadnamespace](https://linux.die.net/man/3/pmloadnamespace)** (3), **[pmns](https://linux.die.net/man/4/pmns)** (4), **[pcp.conf](https://linux.die.net/man/4/pcp.conf)** (4) and **[pcp.env](https://linux.die.net/man/4/pcp.env)** (4).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWJD3I76Z-4Z6ldDb9h0OAvIvXu0x_oiSi3MC3aV3ViPneKxUyrI9W-9HrC0rPKXDd7N4mfUhcAI-U3RJKbbFvW8-BlOXGgd7J3MtHmmcSlfUvNh-uDQEvuZyRzfvaPSKK2-4mpxzpocwXmdcRfpR3elfi1urWZ6UV8psf-sQcasZmmviAdMvmYsm8OuBBk8yAhJ8q7yf2VM839CFogvIIhk0jmSAaGLgiEemp8anLKleKkWw5qxob7H7xrMniVOakw3f9kiv6BmNx5e5T-eWflVuaQQB_BaAmxRfP-406kZS-DI_WAik08h87-NvHgxUQKaiAYJus_qB1AWUK6vhlb3DO1MccmnW6sJ1jgk_d681D54U8GDNDMSFZPsbYCBE00PuasETdxb9Z-aUCvjf7plhrSgeLgQpvbyPvrB6_OMjtzAfeR033JcSlih8iUppxFHfxlBXfVT_Kz4DKm2W4KJmMZRecVRy05yGVgKS51kCv8-2WNEf2A6pNvu9PpaT3MG_sf1B_gQ41OjOpVlNJSIytBPiFXI2zn5W1x_vErS9-dsiYy6p-3ISvCNMV1Y5RJfmFJwzATqbwOmC1iTySXYQgoF23O_jU7wWZG5boxVXsNGfkSIdQFIs6-OlzB4AwgSMg8QU9-J6V02vGOfM3RcQCbQ3eF5h8lFoj-d8BfjBrcncRXdlmpRA8_QvFWTY-wN-fkR2sbHHtZ1KtsfIsvPeYq51QjHDyn73BK06z5uvSSijRNdqCeL8cJSF7HqgSSy0AZHLhtHVaqNP_ecOoSFoAU__y3k8-M1Bljp70c1RZENGp88EFQnaAJJyGdXEpI7p3BBZQLohzd0hz7gaRLVnH42USZFfpmsq4xVT_7Igmj1T5mfGoOCUDwqXMZ-vntGIMwR-S0LHDs_vnVny3dW4Yrd1KUSoZMDz3KFVEaJAlcFVShltjI6TS7-X3haD1bvlUhVemj05LbXaeXtyeITqZk3XJPRgp3Lko-Dzy6BbA87PEg-miOvXkbywNz8wLRU90GXp1KHu-J4GM1yMaRmdvyb8iXETYZQgy_IjE2U22cfNqeUnl-PHxvBy5U-yvHwWoiXGeAMVNUnqwB71JBq3jK0IZzTXxx9xVwDegI-oKsiAbUdgC2K1iEixZn8J20eAMSrfLK4thqrayvjI2wS1XzPEVhsXUeVzQtI5Yp1ZBWpl9EElv7yS0vMLraVl3fnD2UB3pbOB8erxKbxxNHMsZSC0Bsh2dqDTFEcs7wQ_Mf1XjF7gU5UGldHMUNcESxhYpo6YMECYl7NRqMmjwDpLW0FEPtUU1jmn7NOwZK4qOzsAwNKDvyJz3Vz7thNsUURtDr2ENQ97v71BJZAfY1Ezjmj4Gpkkjycj0iLibbBmL59CmZEWByCuvy2x4tSpYq2HruDXYTgQIMQ4L_cGnQbglRnJTHKFFp5bsf7J1K6g9gGfBx5mvejDSh-gB8j3nIR64yqG9YqdYDzeHxcdVDoSKo8acaJzCfxi44NfMN9bjN-5qXbt99UUyKTME-slqjtauW2mWrIkySYepRVPhXsgSZhMsUT-S2cltilVQY3goJFF6VlGwpWt1PyOxJe-aLRec7bHliJPbChfb6L7Pce4W8i6O_io-Q3UUEB-iKiEaJBg5pmP_P6ofrwSC1PDeHu6JuI9DeOL1SH_eRHqU7VD3rdTCQG_t8CaU_jT3A4wSE2RhPVlwoUxCWO8C4sAPtMsI-4JgG-LDyZch71d6jkoQiijE--be3ViJRlxp7cOgChA5nYr9LASBYddcDLo2fSINV6TqUmG_fkUYxd_tSuBONCP8k3ehp5ftnJzxVJtZ5D5kvp3ZUwgYV2peYgFrZQiRha-4rOyLlt4KLGOCWaE-_BvzGz4a3U31IkxkYqPe7yA4QuXqolvL6t83nulVCETPDp9nr2FmV0i7WVrTzsP96wsTGB9NDf8TcnSzYT942cJmcbpyMsw-BlkiFeWVtEf6UzL5vyyx7hhzQ7xpqbLk3HfKjILt1iMo9APY5Gg6vGjHZCxzuoky1L42bm57VnavABFjK1K24ghMdgq7Y-C08a1CyyFxAcr2nSCBQhNm209u4yPVJC3qQgUvlG-G_5dhV9sxuo1RpRj4mhSvufyb-w4EpW3h5lfwq_nnmKec6K9Idrsrg737_iLVheq9zvrxeIzesexv3AOjhqTap4Bd92lIf8g_hSr1H5Vum_PNrp7zN5w1BCwc6Ct2jmxhUwGtUPoN24vkgteIfqAcK9aesCPOghGioQCi5Mb1TiuIy45J_kgX3fdXar_5vArKTIWLm-0mVAWrB0pjzuwsYSbtvECRXJfwEy2hBIn_GzlN8Rvpwxfqq1gLQpDvSXtV0sVCnF9GAA2ie9SGC3BaXLfM6TL-GLXZWuAuqCWY1T1qq8QB1eRYhrYPCoB6wa87jaZsL3hZzUp-u50OhBYGVE4ac5P1Vm_rL2tIX5vhJ0GAA1-7aUzU3VyfmNthIYb2uPrH1ezHLPiTfm9nZN2Y&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ4AmIYe2FqlQRGhYraQ0sywxBJ-9LRgXeJoi0t0h6bPa4lT_w8ju-kUGXfYdTYrtdD1Zsmuk_WholC91L0Ks45L-_7pw)