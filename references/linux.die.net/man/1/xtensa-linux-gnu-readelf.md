---
title: xtensa-linux-gnu-readelf(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-readelf"
---

# xtensa-linux-gnu-readelf(1) - Linux man page

## Name

readelf - Displays information about ELF files.

## Synopsis

readelf [ **-a** | **--all** ] [ **-h** | **--file-header** ] [ **-l** | **--program-headers** | **--segments** ] [ **-S** | **--section-headers** | **--sections** ] [ **-g** | **--section-groups** ] [ **-t** | **--section-details** ] [ **-e** | **--headers** ] [ **-s** | **--syms** | **--symbols** ] [ **--dyn-syms** ] [ **-n** | **--notes** ] [ **-r** | **--relocs** ] [ **-u** | **--unwind** ] [ **-d** | **--dynamic** ] [ **-V** | **--version-info** ] [ **-A** | **--arch-specific** ] [ **-D** | **--use-dynamic** ] [ **-x** <number or name>| **--hex-dump=** <number or name>] [ **-p** <number or name>| **--string-dump=** <number or name>] [ **-R** <number or name>| **--relocated-dump=** <number or name>] [ **-c** | **--archive-index** ] [ **-w[lLiaprmfFsoRt]** | **--debug-dump** [=rawline,=decodedline,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=loc,=Ranges,=pubtypes,=trace_info,=trace_abbrev,=trace_aranges,=gdb_index]] [ **--dwarf-depth=** *n* ] [ **--dwarf-start=** *n* ] [ **-I** | **--histogram** ] [ **-v** | **--version** ] [ **-W** | **--wide** ] [ **-H** | **--help** ] *elffile* ...

## Description

**readelf** displays information about one or more ELF format object files. The options control what particular information to display.

*elffile* ... are the object files to be examined. 32-bit and 64-bit ELF files are supported, as are archives containing ELF files.

This program performs a similar function to **objdump** but it goes into more detail and it exists independently of the BFD library, so if there is a bug in BFD then readelf will not be affected.

## Options

The long and short forms of options, shown here as alternatives, are equivalent. At least one option besides **-v** or **-H** must be given.

**-a**
**--all**
: Equivalent to specifying **--file-header** , **--program-headers** , **--sections** , **--symbols** , **--relocs** , **--dynamic** , **--notes** and **--version-info** .

**-h**
**--file-header**
: Displays the information contained in the ELF header at the start of the file.

**-l**
**--program-headers**
**--segments**
: Displays the information contained in the file's segment headers, if it has any.

**-S**
**--sections**
**--section-headers**
: Displays the information contained in the file's section headers, if it has any.

**-g**
**--section-groups**
: Displays the information contained in the file's section groups, if it has any.

**-t**
**--section-details**
: Displays the detailed section information. Implies **-S** .

**-s**
**--symbols**
**--syms**
: Displays the entries in symbol table section of the file, if it has one.

**--dyn-syms**
: Displays the entries in dynamic symbol table section of the file, if it has one.

**-e**
**--headers**
: Display all the headers in the file. Equivalent to **-h -l -S** .

**-n**
**--notes**
: Displays the contents of the NOTE segments and/or sections, if any.

**-r**
**--relocs**
: Displays the contents of the file's relocation section, if it has one.

**-u**
**--unwind**
: Displays the contents of the file's unwind section, if it has one. Only the unwind sections for IA64 ELF files, as well as ARM unwind tables (".ARM.exidx" / ".ARM.extab") are currently supported.

**-d**
**--dynamic**
: Displays the contents of the file's dynamic section, if it has one.

**-V**
**--version-info**
: Displays the contents of the version sections in the file, it they exist.

**-A**
**--arch-specific**
: Displays architecture-specific information in the file, if there is any.

**-D**
**--use-dynamic**
: When displaying symbols, this option makes **readelf** use the symbol hash tables in the file's dynamic section, rather than the symbol table sections.

**-x <number or name>**
**--hex-dump=<number or name>**
: Displays the contents of the indicated section as a hexadecimal bytes. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file.

**-R <number or name>**
**--relocated-dump=<number or name>**
: Displays the contents of the indicated section as a hexadecimal bytes. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file. The contents of the section will be relocated before they are displayed.

**-p <number or name>**
**--string-dump=<number or name>**
: Displays the contents of the indicated section as printable strings. A number identifies a particular section by index in the section table; any other string identifies all sections with that name in the object file.

**-c**
**--archive-index**
: Displays the file symbol index information contained in the header part of binary archives. Performs the same function as the **t** command to **ar** , but without using the BFD library.

**-w[lLiaprmfFsoRt]**
**--debug-dump[=rawline,=decodedline,=info,=abbrev,=pubnames,=aranges,=macro,=frames,=frames-interp,=str,=loc,=Ranges,=pubtypes,=trace_info,=trace_abbrev,=trace_aranges,=gdb_index]**
: 
  Displays the contents of the debug sections in the file, if any are present. If one of the optional letters or words follows the switch then only data found in those specific sections will be dumped.
  
  Note that there is no single letter option to display the content of trace sections or .gdb_index.
  
  Note: the **=decodedline** option will display the interpreted contents of a .debug_line section whereas the **=rawline** option dumps the contents in a raw format.
  
  Note: the **=frames-interp** option will display the interpreted contents of a .debug_frame section whereas the **=frames** option dumps the contents in a raw format.
  
  Note: the output from the **=info** option can also be affected by the options **--dwarf-depth** and **--dwarf-start** .

**--dwarf-depth=** *n*
: 
  Limit the dump of the ".debug_info" section to *n* children. This is only useful with **--debug-dump=info** . The default is to print all DIEs; the special value 0 for *n* will also have this effect.
  
  With a non-zero value for *n* , DIEs at or deeper than *n* levels will not be printed. The range for *n* is zero-based.

**--dwarf-start=** *n*
: 
  Print only DIEs beginning with the DIE numbered *n* . This is only useful with **--debug-dump=info** .
  
  If specified, this option will suppress printing of any header information and all DIEs before the DIE numbered *n* . Only siblings and children of the specified DIE will be printed.
  
  This can be used in conjunction with **--dwarf-depth** .

**-I**
**--histogram**
: Display a histogram of bucket list lengths when displaying the contents of the symbol tables.

**-v**
**--version**
: Display the version number of readelf.

**-W**
**--wide**
: Don't break output lines to fit into 80 columns. By default **readelf** breaks section header and segment listing lines for 64-bit ELF files, so that they fit into 80 columns. This option causes **readelf** to print each section header resp. each segment one a single line, which is far more readable on terminals wider than 80 columns.

**-H**
**--help**
: Display the command line options understood by **readelf** .

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

**[objdump](https://linux.die.net/man/1/objdump)** (1), and the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWhr1In7G9O7VYYck30eC-PlVes0ZLKfId2xoX-NvWOKofPoEzxQAcU0tn5iS7LvKwo8fC6XKn18wzi-mzVFfR1q7gImnFxi6bDxshPij78CvXNSF7SqngJy0iPbNt37dAxinXeLKP7jpcwQq7OSylFP3vX9mNcX2pRv0XaBy7487iPitfYvJtpwnLKIivv4tO3W28w4VS_8PFdUCoisITY9XD9fpRrqk_ZhQs6bJi-6CDpZc0H16-S05taelHUsFw71jRSTcZBtcAKNmNBXfXLNqTGYxzwdt4ADR-awif-bPfPgirwiB4Qy0HJNuKhj4tybaY-73lPmtEUMtIEWi075WQiW1WyEueNVhtjCRF6TrLnyaWGAyPq_Mha2AytHzTk_gG2mFTxGy7vpNx9ASdcFtSbzhKyFfaKZZRPQ49FkKrFFGczbBAqB2CLjCP_kWaDa0Gh6E90-MCffEEVvCtvkEilBl7kd7LcIXBHXF8v_4aXz0-CLG9Dqrzlx37H6yz5RUlgIO1yiozRxaJJmHBVnfiaAnPq486LajgRfN7b3W75Fpa5Jelao3E8DsRjH4W4kvX45IAGuR7HUZU8hIis1q0x3XZcft9tOUhQGM1LBWWjM9MlP9khQtlGD0EBRcHsoEkzPwBbsMp5f-ZFV8_zKLR6KM0HPhhAgTW4i1sF_pd9xXD7oljF6YC-IY-aWm5VfQi4wNtVNklMVQCsjR9K7DAeJV68V6TfzCbh3WhYFm6KeJltU-R_5aUixYEIWVq2OlzMCgOaq0-mZzTdVA_q57g1JmjVb220mRdfF97al8P4aTojVIRZPEtuw2JXqo6O_Bpk1ey_EJVlmQ8HaZSq2wWgB0AumPgxbHzSlm9054-CTIa502OFjkvO0vkDRT3g-fh4Ik37kRLQxi77W3382Jo3DF7RMu_ZPfmMMs4yfQmjNDZhb-RuHRk3NUp-QLTd_x3GO3HA1z6X91OLoZ_RtVQUq9eGF3JoSXwbkzof-tamjTph6-foRnMHHFhJeM4_Hh_M6r6cbjLAwCd7lEOtBZkeV6Chlpvns4C3VwMN6nTS2CZoVPyuBE6w-1XXJnV8LNDiLK-rKF5MXyVg8Duq7bAbcKFiBCFgG8VxmObyjpLqcs54_oJa95OFkcYhMKHJGX1f7MeDD-KF_dRhIfw0-pngqO0uwRg0X_8PjpBs35vTmptQJD7ZmvGrEB5-ss3K4ZQAbLDRl5boKpZ9DuiuBD7dWjC_elXNsqEb0xZFzZIVlkBQmy4PZixImkn9Rqg8NRHJ-Pf7uZHiSNw-4r-gJd1YayycXWM-7Q6JN_6vAKY8xDRnmUVyEShNAfO3gs7wqOkkCYvdlhhAdcalRcVZ0XeKakQ5ou8RZANB9QQcJGBuTGF4uKBpZziOl-kDyNfSw69yOLHVrdpUhl9UBxsGayIrXP05sEp4FAVyHYibNoxnOOdAZ-XU6Mqau3S8D_nGU9ur92IewpNqlwQNmeRxVkHsl-aOKh4TYYIp9Qh8HqeGCs7DyUBCAqvd8t2Hd-I1761YClTctY3qhR_nZasmFgo7ri5e_SMvFKnVaCOw6lolMI-wKMCvMSJPZP301-0oQZtETWYC9JRIHb_Y8AmJdJRayVetAGF6NO6Xd3Fh43A8fSea6kbkN-EGE7pn_nlngSNYR5iOu8gLI2xnZObKUlMtspOi45phRKJIx_RznWepbv1ES1AAsQtRxrV5yuSbODZc1djicZDlp-z4CpIYkSQzNSHeZLmDCQXyZXVCT5RgzmQ_kQL2Pnw9UU3B63o4V2xbPtwSOSR4LMvqLYVOHRHR4pBPnnrwfekxfp7V96eZypGOgQZQoc21T4yJlgmvTkkIHHKhOb233CNpdXK3YAab3obsurSM0-HUsh7CZrNztbPncTC2XpSYeWATPapW6L1JdxKzpBAH89OOrcL5Z9v28ta4pOM_IYej8eDSSnuXK4-yIIvBVmAJg3CVsdQgFB96aAJPr9CJ8bxYxohRYmq4IjKclt7Q5WB_XqKra8p7JcqlIHVqKRDjRE7-mTbiVmFsL0TDp_yYlETGXloc7_QovBu--ac0aShyRptRvvsx7Ae9D06eQXWAMI0XMdiZ5jEDwbsw6jjkENfOqUd8NchQd0n4gGFPyAAWssZvrxGccnNB8uAXBV09LpgzOkMnmfPxFNe9-47LrhrkEE8F_fabFuSQ-kqmEfuBbP5kOpsa0JkNs91qBt9RQFzTuGH6KmcXpNCFrHZ5LhcXF7wu9oa7qAZq2fRcBQ-UPKj1MiPtu45BFdqzEv_XH50Pf96n_4ya9e65DX5OgmmYOexzI_flRdUD0CbbjxLAfPNqXnb2fmwbD2JFOZOmCIqi5odRvLuXWJrHuNrZ-NXD24MJRa-77-xUZ8Jqt9-QzFJKMARQTpBmI2ZhUpK9X2WgNeK93guBVEUSHNQH650035bv-QR5yKxqH0Ohdkw2Ilgx_7sBBSVwZTWO4Tz3CCT6PgLYH4weFkqjyVftUMEI&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQqD0AB6kRKqPKL4AmgybwQBkA9xcShOp2Fj40pJLrzdx7rubuex7q8ox3ZbgeL6R0XUMr5cr5OQhIMBy4Crc9DGF7etA)