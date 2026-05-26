---
title: xtensa-linux-gnu-windmc(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-windmc"
---

# xtensa-linux-gnu-windmc(1) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXP9hq-2uJ7QC583s39FXiaVmVLTNaoGQwBv2Qsyfnd1D5rqzU4TBddKKaEql97sE8nUqPZ7UvMnx-ZDK4lbMod7iqcCKeLUjJ9_8tpnyv-8F9ZQvOU7A41vd557H2eKnpDqjdr9IB0p7b_y1W5djliVAMyoTAzXukBSWmaxbgDcmqDoD3q1EAATgn62zB25kQBdrsqZgZu1me1oCap4vrJDo6nwi1a3jjWuZ2IUX7MKPbv4wHNov6VxyjqoOoQsCVaSIzVP_YDgc2vkhidFSXbNZh7xXKBegzp2VTZRSwlyzhoNH3I2j4cajcBfQO-FZ3q-ZJtRsoFd0rrcu-q-Bd9OLkhh3GGDR9T2Pphm2iaj0zeLjhbHLVnQZF_aqxzOV2eOmF81gSSpfyG42Y7kpFAbMdtBepoz79TTT22jH_sOsG79XwplMonr_fcrfS1FtO7KHsJrGAxiZd6n4rOz8rCGB06QmsDAGO3V0_9GCMlC4ZMVCEhgTFIhyjhgoMaIT3RvBYyo5Rb95yLAt2cvah5auUly1bBshIh8Qu9ekMcmFyBObn5NhbaVDwfFSEMvQvhQasR3lnBTDII7zTI-4Xj3w6ElgCKeKySnFZHycGmjKSiBR8xCsjLYTnYI0xW9h6V3O62yzUMoawEyTeIgDQC9xrtgoeBJ8aPHia63Xj-6NdWIQzswrDjoMFlwfP1cYyEKdQUuQWxLucz5spgTVMHTDtqKZkjtNlvM-fH6cFb5uB-T4yM24XQO7DwVzA9GqcZDTTwt6oDOyiOWX3Efzl7ittXuA7ZYpAkebIs3UqkenBmesMfTw7kjSo_V4lxtQJzwafwx1We4aGHhL8rLHj5wwNQeYZZC1h_CRfoZ1iFH9oshwZe9HRnQr0mV4sEHPbnBkIDtpOcEsB1MOFz6F1q-Rw6BJL2Jg-CqCxbKeoMEXAkwMb_l_w0e_G6358TLzgNEBiujZvxWqELw2KiDaUlW2LRIFIsWkwmIuIrt0uxPE9HfD2kWiNJizwro-Ey3LDCAwuBqn-Qn7rj3OCDyu31O-9MXdoGpXtcDoyQJavwa7zeNFkWgpObYGkISEo6McYhkAgUBofTr6OaqTqvGtZC3ULyKgrhu4gyzcMFZWZTS--l62yEKkH9_BM5V-znIEK8u7AASdBaJz2N0XveJQUpMAdrbUrSWFQ-0Zx8JNX9qWOBda2zXb1T2GA3Ea_cDeDoRFzVC9BJ-Y5yEPwWaRhF_dGowWdUPPt_4BQIV80PTQRC8JgHfczemWnfLyMQa3stFnuUILSN8vT9JEmTGil2xCIqb9L133HDlcs_rePCKhROZFcRpUNyOdbRNeEUCOyVPeNx_X4AxsKXK3qTz38sG3te5PvwxRwGaE7gKyyyU1rB92a0wdEtjCN41-dKxa9j2RQVjabtkPp5pvKgoc-DP8tgCMWJKcsht5X_fLlvJRfrLm3ZPeGUiZLEtAf_bvsi82u8ld3XjLs467ggcN9lJCXk_No3PgSw4mC1hpTzvCIumNf_pv_nNUWMJ1-oBZ9ah9V_N1yR7QDwQaXgaFW1IVEFYZ_oJf1o4ESP_aSC-mYGrh1BFqH8TjPrABeqmL01BDJws-zlShhXIDQS8j2anA-bk1Z8gdn18mY4KTRTzG-mMpkQOkgZq4a3zTkxUM2Dkd2xtGkUYOsWO_fAcd7GgQpUtJeQHlKqSJXDJg0otLbs9mxRXvXwQFqw86S77zy_n1uPvgFUgeRYWL5uXHhmkqRZ2L4JQDTq2_inSgstrGfOhbW-j9tfGV9GjBSVt1vnd0R35ewPBGvxZtf7tHXNUahZTFLXCnXKO9KUGsgzYEaiPXS8Johra851wklSbyimYmom6Db2A13WM6xFcCOz0tyFPKR0aQIl0B6Os78ZaYUHrGWQVYGxDfGgyx7fKOHleW8LuBjJmvFnBr2awkp_-fC9lenl1xpMorVuAV0Ze9FuHiI7lFpjrKJGf3mo3tur5ow62fdStK2R1jeSmTsLUWf8cOUfg4TlOErdQp_NdcYEnTCkHgszd_lsNVrAzlMUjvGCLBzwQ1vdMyLEjibf4AtF1cfwdrNAMUNAd7s681qaKvYIJURFdu1ooD5eiQwk_WfuCNshD23rloGrk6anRhUMxjx_GRuIfh8MYDBKJZc0IArXFFNPzWb63nGnSHVT7CLHwxAUhn_ZjefyU3cncuFeYuQE0RwcXQa773t94thCsSERuPyckjz4UAJ7h0GxmUXOAxg0wkLcHzgtMmk-wMLAkElGim6IKgpExUfG-L-CrZQ4VSyj3btRbcyy1bXJPAwlHe36TBEVqI0iJSNncb57Z1ar6miM0jJn_fe5s9UL5OiGnOhiLpyzOrLajdsgjGLjK2x9y628ABvmJHvf_NJ453KhEtezjzds1bN0lq8UERpCuPJfKFESeyH8nyfphD-Yf0KFk4HmjFDazVqjVubIyOU88i1iQ-Ir-vOFBWPqO1yEeeFpc7HmG-8Z1xTg95m_fBRZ0eljfw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSEMwXsXsxrpjX2T6sresuJYspNel2EDRuM3h5UGAXLpRgGZk0wxuU_5MSgAd2ed-XfKNHXQSXdxlTOrAYJhrtFd5B7ag)