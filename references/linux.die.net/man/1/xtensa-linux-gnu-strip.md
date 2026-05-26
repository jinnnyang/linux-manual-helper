---
title: xtensa-linux-gnu-strip(1) - Linux man page
source: "https://linux.die.net/man/1/xtensa-linux-gnu-strip"
---

# xtensa-linux-gnu-strip(1) - Linux man page

## Name

strip - Discard symbols from object files.

## Synopsis

strip [ **-F** *bfdname* | **--target=** *bfdname* ] [ **-I** *bfdname* | **--input-target=** *bfdname* ] [ **-O** *bfdname* | **--output-target=** *bfdname* ] [ **-s** | **--strip-all** ] [ **-S** | **-g** | **-d** | **--strip-debug** ] [ **--strip-dwo** ] [ **-K** *symbolname* | **--keep-symbol=** *symbolname* ] [ **-N** *symbolname* | **--strip-symbol=** *symbolname* ] [ **-w** | **--wildcard** ] [ **-x** | **--discard-all** ] [ **-X** | **--discard-locals** ] [ **-R** *sectionname* | **--remove-section=** *sectionname* ] [ **-o** *file* ] [ **-p** | **--preserve-dates** ] [ **-D** | **--enable-deterministic-archives** ] [ **--keep-file-symbols** ] [ **--only-keep-debug** ] [ **-v** | **--verbose** ] [ **-V** | **--version** ] [ **--help** ] [ **--info** ] *objfile* ...

## Description

GNU **strip** discards all symbols from object files *objfile* . The list of object files may include archives. At least one object file must be given.

**strip** modifies the files named in its argument, rather than writing modified copies under different names.

## Options

**-F** *bfdname*

**--target=** *bfdname*
: Treat the original *objfile* as a file with the object code format *bfdname* , and rewrite it in the same format.

**--help**
: Show a summary of the options to **strip** and exit.

**--info**
: Display a list showing all architectures and object formats available.

**-I** *bfdname*
**--input-target=** *bfdname*
: Treat the original *objfile* as a file with the object code format *bfdname* .

**-O** *bfdname*
**--output-target=** *bfdname*
: Replace *objfile* with a file in the output format *bfdname* .

**-R** *sectionname*
**--remove-section=** *sectionname*
: Remove any section named *sectionname* from the output file. This option may be given more than once. Note that using this option inappropriately may make the output file unusable.

**-s**
**--strip-all**
: Remove all symbols.

**-g**

**-S**

**-d**
**--strip-debug**
: Remove debugging symbols only.

**--strip-dwo**
: Remove the contents of all DWARF .dwo sections, leaving the remaining debugging sections and all symbols intact. See the description of this option in the **objcopy** section for more information.

**--strip-unneeded**
: Remove all symbols that are not needed for relocation processing.

**-K** *symbolname*
**--keep-symbol=** *symbolname*
: When stripping symbols, keep symbol *symbolname* even if it would normally be stripped. This option may be given more than once.

**-N** *symbolname*
**--strip-symbol=** *symbolname*
: Remove symbol *symbolname* from the source file. This option may be given more than once, and may be combined with strip options other than **-K** .

**-o** *file*
: Put the stripped output in *file* , rather than replacing the existing file. When this argument is used, only one *objfile* argument may be specified.

**-p**
**--preserve-dates**
: Preserve the access and modification dates of the file.

**-D**
**--enable-deterministic-archives**
: Operate in *deterministic* mode. When copying archive members and writing the archive index, use zero for UIDs, GIDs, timestamps, and use consistent file modes for all files.

**-w**
**--wildcard**
: 
  Permit regular expressions in *symbolname* s used in other command line options. The question mark (?), asterisk (*), backslash (\) and square brackets ([]) operators can be used anywhere in the symbol name. If the first character of the symbol name is the exclamation point (!) then the sense of the switch is reversed for that symbol. For example:
  
  ```
  -w -K !foo -K fo*
  ```
  
  would cause strip to only keep symbols that start with the letters "fo", but to discard the symbol "foo".

**-x**
**--discard-all**
: Remove non-global symbols.

**-X**
**--discard-locals**
: Remove compiler-generated local symbols. (These usually start with **L** or **.** .)

**--keep-file-symbols**
: When stripping a file, perhaps with **--strip-debug** or **--strip-unneeded** , retain any symbols specifying source file names, which would otherwise get stripped.

**--only-keep-debug**
: 
  Strip a file, removing contents of any sections that would not be stripped by **--strip-debug** and leaving the debugging sections intact. In ELF files, this preserves all note sections in the output.
  
  The intention is that this option will be used in conjunction with **--add-gnu-debuglink** to create a two part executable. One a stripped binary which will occupy less space in RAM and in a distribution and the second a debugging information file which is only needed if debugging abilities are required. The suggested procedure to create these files is as follows:
: 1.<Link the executable as normal. Assuming that is is called>
: "foo" then...
: 1.<Run "objcopy --only-keep-debug foo foo.dbg" to>
: create a file containing the debugging info.
: 1.<Run "objcopy --strip-debug foo" to create a>
: stripped executable.
: 1.<Run "objcopy --add-gnu-debuglink=foo.dbg foo">
: to add a link to the debugging info into the stripped executable.
: Note---the choice of ".dbg" as an extension for the debug info file is arbitrary. Also the "--only-keep-debug" step is optional. You could instead do this:
: 1.<Link the executable as normal.>
: 1.<Copy "foo" to "foo.full">
: 1.<Run "strip --strip-debug foo">
: 1.<Run "objcopy --add-gnu-debuglink=foo.full foo">
: 
  i.e., the file pointed to by the **--add-gnu-debuglink** can be the full executable. It does not have to be a file created by the **--only-keep-debug** switch.
  
  Note---this switch is only intended for use on fully linked files. It does not make sense to use it on object files where the debugging information may be incomplete. Besides the gnu_debuglink feature currently only supports the presence of one filename containing debugging information, not multiple filenames on a one-per-object-file basis.

**-V**
**--version**
: Show the version number for **strip** .

**-v**
**--verbose**
: Verbose output: list all object files modified. In the case of archives, **strip -v** lists all members of the archive.

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

the Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX2sgMYoDN1uzILG2g1LU88rCRsavEn1lHiovokrpsb00XJRj4SE_bIn1zE63hSZ19_m_d0UQBEsAAY6PKalAd6z1CNev7nkhy-mJbyP23ab9_f5QKrUQuBnimwlwkl927_7CaSUqTFBtgkY72KOg93XYy8j8FwdVJHCF06XbQKN8p5uozQbVeFvGqz5eixpYevx5J0M77DbcOHgp7ky9ibWfLPKs4EVaPWnM0DBaEHmukTtOcQ2AykjkJ75ht8hmrfhr3ao4dtLNm2mlm-s5YzM0VJwuC3QiGi2f-C67zzeM_xegF245SStgfsBEQQKjAe-vQ0vYjlseu8BXg_pcv-HcFOA-OVvqVYdTJ1BPVMcPT3h8AmjAOdo1F9GEOp8_9vsCy0u_zAK27AyqXKmRiWLGFLZplVXSXdYW_KjXgcGWX4faL9pSDLpUlFF3fcy8eKQy4XSfyB3Tjc_bXDNv0oSFLJieplAR54SoKguLftdegiHdLWuIfrcXIpvMLHIdcExrwyYdWulw1P8RymOicqd2p0SuPxERollH6PLItaU7AnJD_--ToQDSMf3f38vm7_d5Q0mALyQI9U9N9BBak866TS-sP1pUsLUNQim-u58ZASOi4wRUM1Rfw6DT8HQCvI8YOMZjCcXbFvfJgErln2-WjzaZeSkig0h-_pNwkq8gO0Lh2Ci8l72TwvwJI70WdVSxdPHrMpGCocauAvM3BKqFGRGnqQwi7TT-GXouKqSmNpvKostMFl3EjdFVoC0DxiOpCFDqdJxkAdIQ_o5cN7GfM2Bl0OSVwW7hgW40xSV4ndB3vGQEOvCqc1t6_VFN0AIGCHk1FMxnK1zpPkY0Eas9TBa17cnm7M45hqWxYQLF4D5QHicuViYLva8p9ZMBk0q8s8gwv7X97cDw5V5iCkhZ8cOTY4EQNxPcg1M4vPQw5UkS0M15d8nlFNcWoIoHT8poTedQwEj-ROxgr8vnC3xqOL228W_N8Cl7c1aZRHle6MM4zgz-yv_NVSWDWDxq7H24lDm3_7jM9pHXFayYiWTZJLbhnfKJUngLsXJ9dj11znUp_zasjHpIcz-zpf0XGvVRfeOWwbzvo2scianz1Ou20h6M6ma2XE3bX646h0wFivWhwmS-NwcM0b9vSwd4MAEU6U4LuSpE4GzR5Rbhq6oyXSEKMcySdC_HG0kYuIKDKbXpoOKb0dpfcTTQsSohih-89w4J6rY_HnL7oc3otOKkfF5W3XTygny3Lpw1sFUaT4bsDsBQEIeMwX6Eo3IQn7If7z0Xail5KdBQPmhcveGLbgBjvt525uRAjZEMY2ol5UkZTH8_idvmlv1Lq27vW6E2-rVyfQSqVl24kzefYWWp4weuzRxXj_hvfd8U1u0no32dc6BlbW2m42hDxEq3dz5ZFrCPOSvgczHJbIcxb--4mW0rsqFKchQ6xmsOAlIAjsknIERioVBX9VJ2_1o_yRRDzFWnVpbbPlcNomuHU3e2RzmkzaUxLC79X6RZiwBgSlzuykr6YJyuKTGsSX24Ho8oiB0a6Ll6BNqj9j_PkEoWiTx0ebGzJ81IHLKxvqXhSIHQzrEl1lX5hSf9EG_VxhPhlOW6BZ1O1j_j0YBq44xXfLzYuja0wHlaHm_KAcY0pT9t8PuMjMoxbU9mXFM5_K9jFAs0en918-S7pF4JioprPd7yIjxHcAP2UadmqyQdrumLc_PUg1MZlLWkvlGc3epFBE0b5J5BVOFk8W264AJZVwimfA3WDkHAmtP1RGmZgd06E1s_yIGnQGRf4GvSi8Nc7LYStXBoxiicxxs9dR8ntum2oFDog0mh1QxSrv9IUv6ZuWa7B3r1gNq8M_5xY8MGv85zbPCzUiAmozeLdcOqVG_yLRIlv9X5dhWOEKjCrcuk7VWw1l5o3tDhBqmBDAx1lpyX4TE_4rWUD1a8AAKJRkviLe3besAx_qJ0AkNXLRhOcpkM0bYODV4tIAp5ht0nGksm2aH_CiDNpsGv9GU1LrVk5fVzNEk-AgnoctzO3tCrZ9mF6z88MxNFFLoqIOM8sjLkIekWOEl3CPFpkKYe5xxw9VWrXrXQxib-x56n-6ErcDGDLZARJXVm7K-EeYWqPffmtIojfItPaLBHl0LuhLU18-gziZop8r77LscqNL72nQl2SA0eAINeAle1jUl82fMw4ckYFN-2y4Fg6k3DsHEh03AErgNVQHLuKEE2nDPKIfPVbE2NPFWCdrP7doXECTHC_xKkX81StjI-q9n_wJFyQ_1OzxnKI1Q1pQAHmFpr8T7tjW6uDet8fGD_otn6Zkwdz8R7olWd3A4O_eSlwEJ0hreF8pb4kj8VmrwzxieZJ3OAv8yP3zzcAUcBZOGKmLFtzlJPFST8aOB7vqCgZu4lenSnHCdBNH7z7T_hne9l8LwlCAfDgT8g9X-huykmgun0FPO2ud6qgM7YEyQjsZF0xp8ppFOAUw_tcssK7zOyoDaWQ8mZ4Hv_38bAo_AzIkBLEM_aiV_OGA&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQP1CK4A47fO6BK3J04KovfZDSZl12_fYeMP95zBgl0oVX_wfkFWrVF2PnYUomQ_hB5aY51kxCGhEf7MzX_vmvzJSvMSg)