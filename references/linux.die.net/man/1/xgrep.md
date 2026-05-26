---
title: "xgrep(1): search content of XML file - Linux man page"
source: "https://linux.die.net/man/1/xgrep"
---

# xgrep(1) - Linux man page

## Name

xgrep - search content of an XML file

## Synopsis

**xgrep** [ **-h** ] [ **-v** ] [ **-p** ] [ **-c** *catalog-file* ] [ **-x** *xpath* ] [ **-s** *string* ] ... [ **-s** *string* ] [ *infile* ] [ *infile* ] ...

## Description

*xgrep* provides facilities for searching content in XML files. The search is specified either as an XPath via the **-x** flag, or a custom syntax including extended regular expressions via the **-s** flag. Multiple input files may be specified; if none are provided, input is read from stdin.

## Options

*xgrep* accepts the following options:

**-x** *xpath*
: An XPath specification of the elements of interest.

**-s** *string*
: A custom string format specifying the elements of interest. The string format is *base-element* : *element* / *regex* /, *element* / *regex* /,... where *base-element* is the name of the elements within which a match should be attempted, the match succeeding if, for each *element* / *regex* / pair, the content of an element of that name is matched by the corresponding regex. If multiple **-s** flags are specified, a match by any one of them is returned.

**-c** *catalog-file*
: Use the specified catalog file instead of the default.

**-p**

Regular expressions use Perl syntax as implemented in the PCRE library. (This option only available when xgrep has been linked with the PCRE library.)

**-h**

Display usage information

**-v**

Display version information

## Examples

Consider an XML format, for personnel information, in which each person element has descendant elements called name and hiredate. To find all person elements with "Smith" in the content of the name element and "2000" in the content of the hiredate element, do:

xgrep -s 'person:name/Smith/,hiredate/2000/' a.xml b.xml

## See Also

**[regex](https://linux.die.net/man/7/regex)** (7), **[pcre](https://linux.die.net/man/3/pcre)** (3), **[xmllint](https://linux.die.net/man/1/xmllint)** (1)

## Author

Brendt Wohlberg <[software@wohlberg.net](mailto:software@wohlberg.net)>