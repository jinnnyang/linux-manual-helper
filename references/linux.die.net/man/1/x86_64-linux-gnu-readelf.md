---
title: x86_64-linux-gnu-readelf(1) - Linux man page
source: "https://linux.die.net/man/1/x86_64-linux-gnu-readelf"
---

# x86_64-linux-gnu-readelf(1) - Linux man page

## Name

readelf - Displays information about ELF files.

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://res.oa.opera.com/i/2026/4/24/15022475308864.png) ![](https://t-odx.op-mobile.opera.com/billing?a=a13457996252416&adomain=amazon.co.jp&b=linux.die.net&bf=1&bl=1&cc=JP&ch=GOOGLE&cid=a13457996252416&clket=L3&cm=2&crid=m15022477320704&crm=dff71c0cb61b&ct=&dbbf=0.900&dbid=000e0dc040ef0aa73904&dbt=1&dic=1&dm=GOOGLE&dpcid=axmjp-22&dpl=1&drid=000e0dc040ef0aa73904&dvt=DESKTOP&ep=ep8314440202304&ext=sCb7zPfYhzumkO7N_Kj6_lKeobRcqrZ2ekPK2vxQZg6Kcteqv1Hxlh-XRN1u3lY1KQeSLIwasCISko3n-M9xZfdbE_K2lc-9rqJF-xu_4m7gkBQwfk_4qB21vO84wgHcjl_NLgyw4Ky2DG7HK_uVAkxhiF4ShjI-749ZWwGiZgyE6sCzo5xaGhOeOtt4ixCah3a70CuJWzuW5NaAEyKEhzRy6noxd5StQcV4D_CWIzzqc3_qUPNaW9zCqfW69zEV9puVVeWHb8w4Q_LanClgcmTHSwcspGKXuPfn5fU9zvA%3D&extchk=d8775d00&iabCat=IAB22&impr_dl=1778541423514&iv=1&lang=en&m=m15022477320704&mbi=m20_f125&msz=336x280&od=1&ot=WINDOWS&ov=10&pic=1&pt=1&pubId=pub8314431288000&rb=Chrome&rbv=145.0.0.0&rf=1&rip=158.51.110.0&s=s9907021516928&sap=1&sc=3&schp=1-3&se=000e0dc040ef0aa73904&siid=1&spid=166ebbe8b26bc4&srid=a2f304cb-5206-4cb4-9379-762dbe20dc8e&ss=2&stid=624377385&tscid=c87cd0fa720c9cfe&u=ba951917f056972a&urf=1&va=a13257978211968&vm=m13257978212160&ac=USD&ap=0.010148533)![](https://tk.mosspf.net/adx/tracking?d=eyJkYXRlX3RpbWUiOiIyMDI2LTA1LTEyIDA2OjE3OjAzIiwidGltZSI6MTc3ODUzNzgyMywicHVibGlzaGVyX2lkIjoyMDQyMiwiZm9ybWF0IjoyLCJwbF9pZF9pbnQiOjU1Mzg5NiwiYXBwX2lkX2ludCI6MTAzMzEyLCJwbF9pZCI6ImI2NmViYmZmNzY3ZjhiIiwiYXBwX2lkIjoiYTY2ZWJiZmQyN2IxYTYiLCJwbGF0Zm9ybSI6MSwicmVxdWVzdF9pZCI6IjgxcmxqNVViNjRITE5IMXM4VnBrUFEiLCJvZmZlcl9maXJtX2lkIjo2NiwiYWR4X2FwaSI6MSwiYWR4X2FwaV9iaWRfZmxvb3IiOjAuMDA3NjQ5LCJ0cmFmZmljX3R5cGUiOjIsImNsaWVudF9pcCI6IjE1OC41MS4xMTAuMCIsImdlb19zaG9ydCI6IkpQIiwidWEiOiJNb3ppbGxhLzUuMCAoV2luZG93cyBOVCAxMC4wOyBXaW42NDsgeDY0KSBBcHBsZVdlYktpdC81MzcuMzYgKEtIVE1MLCBsaWtlIEdlY2tvKSBDaHJvbWUvMTQ1LjAuMC4wIFNhZmFyaS81MzcuMzYiLCJydGJfYWRfdHlwZSI6IjIiLCJydGJfcG9zIjoxLCJydGJfYWRfdHlwZV9zIjoiMiIsInJ0Yl9pbXBfc2l6ZSI6MSwiaXNfY3R2IjoyLCJkZXZpY2V0eXBlIjoyLCJsYW5ndWFnZSI6ImVuIiwiaXNwIjo3LCJjdXN0b21fcmVxdWVzdF9pZCI6ImEyZjMwNGNiLTUyMDYtNGNiNC05Mzc5LTc2MmRiZTIwZGM4ZSIsInJ0Yl9yZXF1ZXN0X2lkIjoiODFybGo1VWI2NEhMTkgxczhWcGtQUSIsIm1hc3Rlcl90eXBlIjoyLCJzY2hhaW5fY29tcGxldGUiOjEsInNjaGFpbl9hY3R1YWxfY291bnQiOjEsInNjaGFpbl9ub2RlMV9hc2kiOiJnb29nbGUuY29tIiwiZGlzcGxheW1hbmFnZXIiOiJHT09HTEUiLCJ0Y3IiOnsiZGVtYW5kX3BsX3J1bGVfaWQiOjYxOTd9LCJ2aWRlb190eXBlIjo5OSwiYmlkX3RzIjoxNzc4NTM3ODIzLCJzZXJ2ZXJfY2xvdWQiOiJsaW5vZGUiLCJzZXJ2ZXJfcmVnaW9uIjoic2ciLCJ0cmFmZmljX3R5cGVfc2l0ZSI6MiwiY29uc2VudF90eXBlIjoiMiIsImRzcF9pZCI6NTIsImJpZF9pZCI6IjAwMGUwZGMwNDBlZjBhYTczOTA0Iiwib2lkIjoiNTJfMl9jcl9tMTUwMjI0NzczMjA3MDQiLCJjX2lkIjoibTE1MDIyNDc3MzIwNzA0IiwidmVyIjoib3V0U2VhQXBpIiwiZHNwX2N1cnJlbmN5IjoiVVNEIiwiY3VycmVuY3lfcmF0ZSI6MSwicmV2ZW51ZV9jdXRfcmF0ZSI6MC4xNSwicGtnIjoiYW1hem9uLmNvLmpwIiwiYWRvbWFpbiI6ImFtYXpvbi5jby5qcCIsIm9yaWdpbmFsX3ByaWNlX3N0ciI6IkFkeFJhSkZKLWtvOWo0VlktSUwzVVFSQl8weXhiMmIzMWN2VzBjaElackE9IiwiZGlzY291bnRfdXNkX3ByaWNlX3N0ciI6IkdvWlRhR3UyV3RicE96OHlobjhqWWF6enBrTFdtVHZ4cUEyUmdVbTQ1YlU9IiwiZHNwX3BsYWNlbWVudCI6IjYyNDM3NzM4NSIsInF1ZXJ5X3RpbWUiOjI1OSwidG1heCI6MzIwLCJibGFja19hZF90eXBlIjoiOSIsIlR5cGUiOiJhZHhJbXAiLCJleHBpcmUiOjE4MCwiY2FtcGFpZ25faWQiOiJhMTM0NTc5OTYyNTI0MTYiLCJiaWRmbG9vciI6MC4wMDg5OTg4MjM1Mjk0MTE3NjYsImRzcF9yZXFfd19oIjoiMzM2KjI4MCIsImRzcF9yZXNfd19oIjoiMzM2KjI4MCIsImZsb3dfd19oIjoiMzM2KjI4MCIsImh0dHBfc3RhdHVzX2NvZGUiOjIwMCwiZmxvd192YXJfd19oIjoiMCowIiwidXNkX2NueSI6Ni43OTQ4fQ==&auction_price=agJVXwACs78FuZEAABO7Bw96BwZUitOapXdp3w&pixalate_mark=0&doubleverify_mark=0)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSHD9qRfWptPpBh0gSPlnjryLKruA1R8NB9oYNYP4e_nvikUvix1EkqjT_hBYKONBnlSSA3AoKQKbmAC2iVjq6iEz67eQ)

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