---
title: avr-addr2line(1) - Linux man page
source: "https://linux.die.net/man/1/avr-addr2line"
---

# avr-addr2line(1) - Linux man page

## Name

addr2line - convert addresses into file names and line numbers.

## Synopsis

addr2line [ **-b** *bfdname* | **--target=** *bfdname* ] [ **-C** | **--demangle** [= *style* ]] [ **-e** *filename* | **--exe=** *filename* ] [ **-f** | **--functions** ] [ **-s** | **--basename** ] [ **-i** | **--inlines** ] [ **-j** | **--section=** *name* ] [ **-H** | **--help** ] [ **-V** | **--version** ] [addr addr ...]

## Description

**addr2line** translates addresses into file names and line numbers. Given an address in an executable or an offset in a section of a relocatable object, it uses the debugging information to figure out which file name and line number are associated with it.

The executable or relocatable object to use is specified with the **-e** option. The default is the file *a.out* . The section in the relocatable object to use is specified with the **-j** option.

**addr2line** has two modes of operation.

In the first, hexadecimal addresses are specified on the command line, and **addr2line** displays the file name and line number for each address.

In the second, **addr2line** reads hexadecimal addresses from standard input, and prints the file name and line number for each address on standard output. In this mode, **addr2line** may be used in a pipe to convert dynamically chosen addresses.

The format of the output is **FILENAME:LINENO** . The file name and line number for each address is printed on a separate line. If the **-f** option is used, then each **FILENAME:LINENO** line is preceded by a **FUNCTIONNAME** line which is the name of the function containing the address.

If the file name or function name can not be determined, **addr2line** will print two question marks in their place. If the line number can not be determined, **addr2line** will print 0.

## Options

The long and short forms of options, shown here as alternatives, are equivalent.

**-b** *bfdname*
**--target=** *bfdname*
: Specify that the object-code format for the object files is *bfdname* .

**-C**
**--demangle[=** *style* **]**
: Decode ( *demangle* ) low-level symbol names into user-level names. Besides removing any initial underscore prepended by the system, this makes C ++ function names readable. Different compilers have different mangling styles. The optional demangling style argument can be used to choose an appropriate demangling style for your compiler.

**-e** *filename*
**--exe=** *filename*
: Specify the name of the executable for which addresses should be translated. The default file is *a.out* .

**-f**
**--functions**
: Display function names as well as file and line number information.

**-s**
**--basenames**
: Display only the base of each file name.

**-i**
**--inlines**
: If the address belongs to a function that was inlined, the source information for all enclosing scopes back to the first non-inlined function will also be printed. For example, if "main" inlines "callee1" which inlines "callee2", and address is from "callee2", the source information for "callee1" and "main" will also be printed.

**-j**
**--section**
: Read offsets relative to the specified section instead of absolute addresses.

**@** *file*
: 
  Read command-line options from *file* . The options read are inserted in place of the original @ *file* option. If *file* does not exist, or cannot be read, then the option will be treated literally, and not removed.
  
  Options in *file* are separated by whitespace. A whitespace character may be included in an option by surrounding the entire option in either single or double quotes. Any character (including a backslash) may be included by prefixing the character to be included with a backslash. The *file* may itself contain additional @ *file* options; any such options will be processed recursively.

## See Also

Info entries for *binutils* .

## Copyright

Copyright © 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009 Free Software Foundation, Inc.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled " GNU Free Documentation License".

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVwno0T6iggQBH6_7wS_IL-17EvNzVSjPAzFZr7K5AGhQeFZx7DK-I5EHax5ma1mG8CbwbAyNd5p1t9foscGbfcCymewSDSaI9io4PvXaNzq04TzhfesyeYfuaBnSmkcgu8LpqXgOhhlHwueARXkypD8eLnxQbHu35jndU4Gh0mlgyp1HipTmIvb4ykLBqVVYYVUi4o8GLjQKCkMWN2TIz_cZ8wX6h-umRWs5jBAL-NotCrqK0lYel_C-KOq6xCo4ihewKoCIQfxN02eWkqBc40oscgRxgN7eAezSeCp28YNbtUfzHuyZknTHttWjPnEKpvh13lkjASpAtBO6XKN0PotiFq8hE2_uFzJAiGYcrqGltfDxDz7DHSqrrTJxd3ycP4uv3GDkZJwkrK4ng6FCc83REokiOZoIil9BvXCykj2E667BqXa1eNPtsH_5qtbSKAGntrWTAHG-hh8oxUIqFucAvxG5LppcLWVsjGJBM8cOWt6shXZqY71QmPN6fO6j0PV-Sx0WUz9haxzHso5fJRNgnpnqIUFNCTSZKFTgR2f2rwsje9Qgj6oOWqnkLAsFmGXHavjRxYiZnxyc7EDUPx-cLqab539M8Vxc8WLYibDeUSXjrDGJDrBQe4RWMqWvr7TDkt7Sl0pl23zncHTY-SL6_rM_orpa49KwcLBo6qqdiSX5KsiffDuPVpBgH49uSNmj22uSrLUM1ZedWRh0vKW7Vkz9RmWmouMXIbiFuCw7baxDObEviq9hJjJiTXrh_FpXfXPinkvhiK-E4t8OrYryocHne1a_aTRfJ78MQANmULAvRaNbuQDPfTnGbqx_2sB5WCjCmYXhs9NWqO9HsWj6xL5bfMQ8D1cVixJExGyBeDAAgk_WcWPVw7yJxbgfow4xEs1PSFw1ilWyn5RwidcOtdaAQ4EA-mgd31Lgjg_4JJVqdv_MLD63YKvZimbrZMU9cV5OlEuvQacz9bjJtbwWwiuwyPkEFuhiIROgbIXOQ1K78KSwL8tmH04AgUHpEaa99WF-Wnjw2qn8ppXNLx4ZrA4NO2zoSPI2HN1nRF8mXW0UsZ-767Enc5WBm__P5vBQZmuRZgwTCSa9ZOD-KjgBXeD0pW-sGtB9rIv8r7v8TI-YqHBG6_aPQ4r-YR2xsh9JRkIdr8PkBmSxTSDhteNUheDBmWTAv6s_vxSs56NHilpr5tnAbpyQhw3-TmCuj3h7fpBJRfVkzmkA29d08uLBpsP6N2FzAlB0iDCjdDWAI8oNejttJAnwT2T7He2oeVk9EYwKNov7Ur6XO2uZPrIMkHE_LZNlNL6fmdnyfaEqkjsl_BmD7CuUjn2B7I6rQdaZPvIyswSMjHgmJ1E9iQUSQS9616DLs3R1PLNSIpYIHRJuUVb8Qoo0ECWP7EBJlNgysFbdD5Q3tBu9AVdH2uYFqO1eMyTwt1rBUz9K6b-zxKrCJkrpeKQGrzWav3E3_RTnrm2e2GYyN5JorZaE1stY0hTyRY-Ccyj9cImDsaOOsBOxDCxR80vQzmwAySEHYN_h27wyKrrZI3YwygIUcCwWbH4RXqhLVX7Wf5vAAafSAAFZil8mhFDXaEgID2LvDs49i_1ccIdVyAFPvf9iUfcepNhr8IlOjVQrHs5M5rTwuOxorbXDP6-2EdnHKhHWILScgcera1rAttPcVG7ycqzyyfTxgHytbypiFLPNkinOeHkDgO8WlrEFP2w6emoEYiczEQjC0v6RaAGkrvaPvNrCHMGaz_5hwvjKRC1sRxJ2cTrbkxjDYssD_yboBW6uDpjkBfFpFcxeNcxPOq-Nx-SCGf_212TWZK7-vYsGzYJrCUwSWI1GjOCEJ6zS-6PROSvY39NAXcGb8W80G0XenMjXthVBsqb--s-wX70xKzPJ4dgxwfArNzdmcAiqUXG9sFTY_CTXwt4rmPTpDkaQwTnpUHpqNaCBY8wV3bm2OhxyZV-gS5bvvrLrVtWKm5N9yIy9vlqbqj3eBDxpuAl1dhZj7g4aClTDYZoWGMPKIFRlNCGh6V50XBKbLLU6FrXoGgaT3KuvAst2neJ5DHdSgE19ouLvG-d5K-1tujApXq6xEjUxTwkCdRENAKwinSYhn8O4rusd0vzvQDp0CCC7pSENZJILvlNEftdcBXUygp3EnOltKPQ-nsUPVoyVmh_qrN4UpIz3eUy3SQSVPet96pn5oNq_MW0AkL0spjlWXrbtiFckwhA7BoFOddGXQHym2Y8tBg9svGR69zcHkGKpMkwRznwfOYR_yCLk-y7ZGx7j4VWmRXQttKaRUGh0KAVPApXkqzdQ9Ku8VszhibYhTprRII4hO7vamkJmG29xhLUNxm_BqsIKTAH4Vy6BiPEemqKw0mpIee8_lHZ0KC796muvjjn48QSHeTVQWJNBLB2L64JS4NtJr13IpV8V0afsrP19ypF-I6YtqK1Xx00SGL5bmlK6Pqyd_FKaw10IklroDL_e0FB03MN6SKRpHSGKpqvMY1pO_keZA&opi=122715837)Learn moreReplayLearn more