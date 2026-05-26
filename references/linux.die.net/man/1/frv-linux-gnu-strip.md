---
title: frv-linux-gnu-strip(1) - Linux man page
source: "https://linux.die.net/man/1/frv-linux-gnu-strip"
---

# frv-linux-gnu-strip(1) - Linux man page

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

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU_wiWv2RvWN1alsu4eHwPhuCp84_nvHtQDa7MDKWb8ypUUJor9m4vrhNbh90McXGrE_erpUpLTxo16J_wKshOlj0kJQmySS5AKHEUYkht4f1HdDb0Uz-JaGcubdt4EMuyRkoaYAXrFU8ttuo3mdHvSI08p3rFD-jMO5aDw498Ox5tIimjaXp0QU5IidDr9e3_EBkTqETPApEbo0OO8l0WM2V9MDdxhcuhtoztz457AJizYPItNL4fYrHtvrxU_jACUJiIgXnx0V_XjY9j5exoLjBXzSfijK1clNWKqmsGwkRB5qv4s0oy1J3-UJf7pZxl-BJWdjLfCiqPEeBuui9yGiCqnVN8mqwy1gTeKXutZ3ZN8974_DbDDIE79BH3jpmKV4jVze3PjF1Na6UtFLONDStQSD_v6YwQQrFy9EG1Xt7iPvjGDJ4Ts-cn_dvyEGnz0zjOXbop5-YZk8Pc3UkuhwQ-7CWmS_ekHYNZ2tFkYXKmTfXTPr1PPlDD3JJHSWDpBOBqJVXS6FHtFP9CeFk9uKpDMr3QfGZPaIFnRc2XlZldwS5F-QMqs0dzacFLm733j1wlGvbhR6AuoqJhvH6sSqJFAsLjnLx7pPHtgd6dkKUyFsiHhNZomJr-PUQc4zKjPGCtgsz9V79uT-sJoKOX_p1V96_iTz4zsxbBDev-SYa1C93Z0RdqJWNJkXtbl8WjnoKHFsW-YntSPcs-4aO-zY1VCkMZy-KTb7nSegh_aO5OmLQPjvbUHdHUhta5_j_OIbkvOHfFR7AbUscfBDQmeCtHJhjs3g4IOS8x-G7KJMv5KkJipoJr-5ditux5_X3LPuoc-3lffmcZTlitUP4gMvxoYhI0i-oSyO_y-cwssi13WjMORvXC2WTYEMRmsxypFjrBhE8Pku41VvhpPxCScJoJp1W8ZGuez140YSrUyS0dgGsVpDeL_byoY2PbIbAzt29A6mgp2lDjh_LPvTs-5-2hS_6xS0i-MBo7kl4l23rhi1XOPprA7hUH4qsxN68hGmhAvFRPoboaHVcU6paH7jwjEY1cyUUbQcLn1ZsM7In1IMMrr_ALEjiA7jrBYpBzO6QzQib_2AIjNGnQXGu3TpTOKUKT6nze_kvTAnAymwbDzta_I0BGdmtXkvWpatb67Yftt5V48Beha8sda2192ORfua0v8yHNFB_xLn_w2EVWQmObPyTB2k96wgkCm-KavTsgkrKhT5MkDPLsm8ApLVw1sFB1kcveyLdPA9jWN8Q2MT0YQoLMEQIzmEWRah3tKiRZNC5Txs0pTPYJ-DgDDncgjXbGOtbccNBLU8QdSTv-DyftAEJJkUNmV1XUKEYOUH_ZwOaDJqaPSDo2JjLsuuA56vG3y1QH3DMgtelukKg46F1G9zlzpLleP5xGjKJAhs8NS0r4sCN6H7Zegu7v07sSzAktoy7r68YhFX2OxRx5lIF6KB2-ReiInJNyoXTAJUpbmNoCfXKWPYeI80pvCMPocQlVn1jtiWE0pjwEG6aDjoLQKsgj3DU6dSHtc9P47vo9De_D_0AQ4l8F1HM4JEIV9joM4I51qvS_vekk46vkM6zAxn_DdPJZMPNE2xIfTFxAnJYArJ3Kvv0kSGh7aKEmlu7wGEG2Dgo78RYmuxEdUY9R55m2Z2d1oEGfeXN3mg9yAjm2u-Z1vGszXs7bJsMUK2IlF1tsJVN55v28fgnQ4FrMgxtkwnkswiNkJDS6Yt4DKuQjEZbLOlhulXgzxbq84zBpXH5lR7CcB5747YhBzCvzEAvhUZyVU_S1-RRcIihU24OeVa_XRTeFCrqWOcsDw_zaJiCyEwmwKNryr8vqSf6udkHy63g2DLpmLhsYlUNruUwFhZG1fXEZfl_3Y-LHQ6Nns6BfAR_bOo2B0mn4fo1AoWDbAk475u0TApZD1RVqdhRRq6po6Ol-Nurc7OsxQrnpE4T_U5T7WyuPqGkHFHkHdNdJgszdLOEgMY2nf1XZDDUjL8hbSh_Y0bpiGyzVBVTu-Kw75W4Irl--sruYQs6g88mcA_IZW6-6BzwbcyOrj2jIpC6wz6mQN1zbBLXd04NBDPbgtHoH7G8Un8uDCPuwnuXgzFsAJd4lxQuJMOLS01kJTQwRDyghh95bxZalZ6lhAeRRY69ks_ITqnCnj8pwJmMklsjgo-CDtIC8o7uvgi0v6whUS6O-JrV-z_-HljJ3ZvFktAlpMhmYt9wMA4IinFDarYv0A2a019xYb12SbuFQzLftOoBOlsBBtQvUlXOZ2S_8WOZxHwoR9v-q-2ytmAs197wcPZlMxtyES9ikunIDu9Qq7FiVxqyrUWh6oa5JKqnna79pCZGZDlgboj0XhBw_zUtE9IJmRILO1KaU7g9PdncLhYVrcLSqmfV-IXgRnnjdouS_x3F3cdU1SoELBggB87Cf7d8bXoK2eWY8XJt9iBGfM9YrqndblHHv2Jp-V21H-1ICbnl7Z8jSZF1RWaR_XbOO-NwRCi3X3oEZBSSRdm2RzMQ1AlvbIEBxAwVlDdsnIck-Sbhw37qBQBBCkVjDi6iONwkxU1WVHfZVYcysNHpW5a76QBnH4agMuSRaYWNxho3pXF68c7Vo7-PDw3F_6nMXcEPsffadQqWi7kKOUTjPoedx23SYq5jlh50-yEIBho75GE8arU9APJGGtCy7mPEWw4TjpXTof1-LSbwI7xb-MxVNqhvI4QKgBPUo5G_Z6riBJn908a8y2Qv1bFc697wNiox0OhDP7iF5pNSNAZFGK3MXyRzWXZFoJ12k_kY9wcDJbx0V0L3tVLHAsKZxQeJ5aw0vQFOfme9kfF8_U_hQ2duxjjkJyHvwcUztbgrGIVmJTGBQ5b0W3gWEwNM4SaHcEyiefkwLeodv1pm-OxW68lmrYK7TH0E98vWu1TcBnDddJPBZdRk2CVNAk7074gBicGZSf4cYd7hivvMAreaBY8RyqYWGb2FeEeg&opi=122715837)Learn moreReplayLearn more