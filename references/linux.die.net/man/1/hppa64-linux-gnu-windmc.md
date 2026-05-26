---
title: hppa64-linux-gnu-windmc(1) - Linux man page
source: "https://linux.die.net/man/1/hppa64-linux-gnu-windmc"
---

# hppa64-linux-gnu-windmc(1) - Linux man page

## Name

windmc - generates Windows message resources.

## Synopsis

windmc [options] input-file

## Description

**windmc** reads message definitions from an input file (.mc) and translate them into a set of output files. The output files may be of four kinds:

"h"

A C header file containing the message definitions.
"rc"
: A resource file compilable by the **windres** tool.

"bin"
: One or more binary files containing the resource data for a specific message language.

"dbg"
: A C include file that maps message id's to their symbolic name.

The exact description of these different formats is available in documentation from Microsoft.

When **windmc** converts from the "mc" format to the "bin" format, "rc", "h", and optional "dbg" it is acting like the Windows Message Compiler.

## Options

**-a**
**--ascii_in**
: Specifies that the input file specified is ASCII . This is the default behaviour.

**-A**
**--ascii_out**
: Specifies that messages in the output "bin" files should be in ASCII format.

**-b**
**--binprefix**
: Specifies that "bin" filenames should have to be prefixed by the basename of the source file.

**-c**
**--customflag**
: Sets the customer bit in all message id's.

**-C** *codepage*
**--codepage_in** *codepage*
: Sets the default codepage to be used to convert input file to UTF16 . The default is ocdepage 1252.

**-d**
**--decimal_values**
: Outputs the constants in the header file in decimal. Default is using hexadecimal output.

**-e** *ext*
**--extension** *ext*
: The extension for the header file. The default is .h extension.

**-F** *target*
**--target** *target*
: Specify the BFD format to use for a bin file as output. This is a BFD target name; you can use the **--help** option to see a list of supported targets. Normally **windmc** will use the default format, which is the first one listed by the **--help** option.

**-h** *path*
**--headerdir** *path*
: The target directory of the generated header file. The default is the current directory.

**-H**
**--help**
: Displays a list of command line options and then exits.

**-m** *characters*
**--maxlength** *characters*
: Instructs **windmc** to generate a warning if the length of any message exceeds the number specified.

**-n**
**--nullterminate**
: Terminate message text in "bin" files by zero. By default they are terminated by CR/LF .

**-o**
**--hresult_use**
: Not yet implemented. Instructs "windmc" to generate an OLE2 header file, using HRESULT definitions. Status codes are used if the flag is not specified.

**-O** *codepage*
**--codepage_out** *codepage*
: Sets the default codepage to be used to output text files. The default is ocdepage 1252.

**-r** *path*
**--rcdir** *path*
: The target directory for the generated "rc" script and the generated "bin" files that the resource compiler script includes. The default is the current directory.

**-u**
**--unicode_in**
: Specifies that the input file is UTF16 .

**-U**
**--unicode_out**
: Specifies that messages in the output "bin" file should be in UTF16 format. This is the default behaviour.

**-v**
**--verbose**
: Enable verbose mode.

**-V**
**--version**
: Prints the version number for **windmc** .

**-x** *path*
**--xdgb** *path*
: The path of the "dbg" C include file that maps message id's to the symbolic name. No such file is generated without specifying the switch.

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW15u1MgOVPiw8mDg8v2qILpugWhYJ9JgvDllwnDY2o2IH83qR-aQAZEOiVRHVMX0EG-yVD135PTJ34m3iD3n19So_NKZ3fbPjGQeDDODyxroQSC1ybYNbZTghrNYgaOvRnkevQiGM-Qy6lR9XjQt2pJilLCA6RQNpltCnRkziLZAI2cOPWoA0wA8q2k00evk67CQlX3Qmktr6ZUi5Im_fBYa47fEhQjof-xAJhtjNRTZy7_HdnG6vp0c4wKrOKT5UhlXhbSgOQaqwrSvUcUfitdHVtsFxLRUtktsV85g_tdfTydLIDtYn0p_bMJvVZyIXd87cW-n6yhCyLHnvUn4n2QW_BVz-wtfvFsNJodbfPNQj_aoOD3q3oEo9GuMrGHHxJ8c2m_gfRJCMhi1yXDJjl_71GP0aPrQQE3aOqf0WF18KDoLZWUKrz0XCIft-fzWxIH9s6DgXX5WXDlW5EiS-1JVUdSjZ9WnOkuNk8cku4F2bJ1j1CLI12bCZZrtsV4v1TaHAGQPOBBH_r29m5qT1gTHLDUwOOjdwO729fti0cyUpk_y58q_iB4s3eSn6HXBBGWanIDe-XKOJVXOk245JkAlK-_Nj3PcwvP9bQt5_7C9DD41yXWeFfOCu1iMSI8jMVqCzVxy_o_V_pBvVWrLjnAB28i3EMoLhcOPcDldtYMJk0ISeYUokDEezJiayGRN1FYReEKRTj8kzZDiy9UChAC4OkaXFUSfyGztcj37n2wSnus82LtlaksCcebjkklG_FW8VIzx6xmAeUjx17g3qATuYyv12TfngZuX8T84SheM3e_ohbt8lgk-7yaBvCe8fdbit8Vbg2AlrbiFRd80jalptoMr1r6jUoEeHrxDXbSnNpSXdQzlZANmt5wtJ3UGi08bucfU28EdX52raY3RIEMwCSPZuiA1n090AO2Mb_yjmrgD3WS1-ri_88lTzlfBC3NSqy0CWhD8SEXNzBeadbDbKZlFnAJESg-bXhhrM2AuaumuKivIMpxBn7TDkiakxmRoBMA4JzDLxAraDbpJsb14ED9NE2TDyIY4Ji52dJkGH9MYoEKEK0whdpACFt4_EWYObRhmNAxRt8Z5uwt8YAhF4CODI53Wh86nIn5nXBukuMx3ZixeLfNs4X3qSDt-O9RTf1nonHiCLPahLz_WnV4mIe5aiN1fcKk58u3emU9ml_jh6k43g1Iu57iCL9112GoDcU9QsV1D15Rquu136aEwsWstEcv6CB2WMkMQMnEpz6gEe2l8fILwPEO4P3idW09yKatIh27w3yAFZKkHK4rVU4nlWSgz2koZUb2_TvKuPvriMAzUfDC48b00-shKSDfxi43tJvXh9doD8Qvjq4FzIIG8E6tHYaaq-UbZOojz3dStsDm1baigMv4fvRGolzZZd6cCvwN9WvGq0UqrMApdVI2YvBS5y0jaE0egrG5vZUteEDGHmkJ9Q98qosksd44Ibhrvtq19dskns58FV-mRgeGHA3UC1gF78Q89QFQMclJkTd9uucg5QXnZQhKrzzLH3lw_myuZOnAo9tWmXCjcJZX_nwoCCtMeWT6v8spYXiREsceawxL0y9hqfZyRjSkqoVIsmtvUx9pPmbto739V8cHvVYDaHi8J7ehIRR5wNawG6eTlBGwlIoY5E8kG-mHY2awXBJJ_nat6LVzLumHfBlg9heztk0Jg1Ch673xWhWV_K3Dn5IvN2v2XijAI9a_D696KVx46est4zLYhBrKVvzk3u4IAOFYf_TGWlbgFwwDTRr9-K7LZ1ibnPPzVMPVdjd82OAW4b_9wDzyLmlcxiuWCpvfmyucgm0nxEHAoLQwGqRjq_Fz9kWoh8mblgmNLzNqc35xSU3P71Y2cdKjVVCBvoWd5dhXk2FcICpnEbh2x_9pJ2QtrOLszCmR3cMnImM8qf33aDwiXi3VyOTeGMEqvJaRmf53eV9o5gIDQpAFctPhogYUS6iaF5W1CoVV7hw9war0cP32NhDceSANQHUw4mJk7g-Ows5VvG5HlnfFKZ0sOsiI_qPMq7XPV4kC5g4LDZpQJTgWL_3JEzbuP003WeL3lKJ9j-hMP2yBBzTln8BYzOZct-0Npa3eQcYBznvTYxAsVzR0WQbeDimPX74fpAMTMfxMJCQXFjz91e-C95ON7GUOuWCNeL11aFtuOSZyxg2V0dd8a17wuicIToDIhH3gBLT3VYrYUxShiqmrgda-QemsTCsfxF44-Bc4cDH4Vu10P1DltYvt2Rwz9iBQVjNFxnGIAuikRqaZVPNwheejqM9Kjs7KuLQqx74UD9FzyA8VAic-qr7fR7-TfecZhqenS8DVMJR8-U-babXGzbk0QWPhLUn50NIxQ9UQGGtpkL8dRQtNasrkNoDszHsX2QOWOdEHcw1F0ySrMbiDTSNaTSrgtN7BLkiDFl7gqYwVGRL7i4Y0PxPVcjSwAA07V7fNVRNjyEHIRWlHOn2YaKyrhXKdeoBjjB-Pv5Jj5i_I-M&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQjpIoj_GZp45BRkkMTWHaH3fmCWOvu2TT-7od__Xel5192ojCQiHofHsgTqw6wLAi4j4CFMvDVs1Z5_3XLmk_KlhzTiw)