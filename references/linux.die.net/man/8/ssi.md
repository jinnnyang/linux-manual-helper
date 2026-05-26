---
title: "ssi(8): server-side-includes CGI program - Linux man page"
source: "https://linux.die.net/man/8/ssi"
---

# ssi(8) - Linux man page

## Name

ssi - server-side-includes CGI program

## Synopsis

**ssi**

## Description

This is an external CGI program that gives you the same functionality as the built-in server-side-includes feature in some HTTP daemons. It is written for use with ***[thttpd](https://linux.die.net/man/8/thttpd)** (8)* , but should be easy to adapt to other systems.

To use this program, first make sure it is installed in your server's CGI area, and that CGI is enabled. Then set up your URLs with the path to the document you want parsed as the "pathinfo". That's the part of the URL that comes after the CGI program name. For example, if the URL to this program is:

```
http://www.acme.com/cgi-bin/ssi
```

and the url for your document is:

```
http://www.acme.com/users/wecoyote/doc.html
```

then the compound URL that gives you the document filtered through the program would be:

```
http://www.acme.com/cgi-bin/ssi/users/wecoyote/doc.html
```

The format description below is adapted from http://hoohoo.ncsa.uiuc.edu/docs/tutorials/includes.html

## Include Format

All directives are formatted as SGML comments within the document. This is in case the document should ever find itself in the client's hands unparsed. Each directive has the following format:

```
<!--#command tag1="value1" tag2="value2" -->
```

Each command takes different arguments, most only accept one tag at a time. Here is a breakdown of the commands and their associated tags:

*
: **config** : The config directive controls various aspects of the file parsing. There are two valid tags:

o
: **timefmt** : gives the server a new format to use when providing dates. This is a string compatible with the strftime library call.

o
: **sizefmt** : determines the formatting to be used when displaying the size of a file. Valid choices are bytes, for a formatted byte count (formatted as 1,234,567), or abbrev for an abbreviated version displaying the number of kilobytes or megabytes the file occupies.

*
: **include** : Inserts the text of another document into the parsed document. The inserted file is parsed recursively, so it can contain server-side-include directives too. This command accepts two tags:

o
: **virtual** : Gives a virtual path to a document on the server.

o
: **file** : Gives a pathname relative to the current directory. ../ cannot be used in this pathname, nor can absolute paths be used.

*
: **echo** : Prints the value of one of the include variables (defined below). Any dates are printed subject to the currently configured timefmt. The only valid tag to this command is var, whose value is the name of the variable you wish to echo.

*
: **fsize** : prints the size of the specified file, subject to the sizefmt parameter to the config command. Valid tags are the same as with the include command.

*
: **flastmod** : prints the last modification date of the specified file, subject to the formatting preference given by the timefmt parameter to config. Valid tags are the same as with the include command.

## Variables

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX4RmF26u_cBb0GWcFucUAEt4ZA8crDG1kmqTiZtxDCGZP0wwIm9S3yR7mZlGpDJBVPF5ymkwz7z14CREqYCFeZlNCKgESxTlkAZh1V049xtGy1nybgt_dF8nucMFzxj5NlRR7TAN-Q9JIts56CXQvGLgSeseiCnsLSRzWU3fia9u2AjvnYFJcpY8mFx1Z2Juyeiga_7b7XXCYEgAmyR17mN3Ixx7xmKHgbC7m6P4KV9iloLbCMiGCPGBlxgECa0Fd1goBbP_NRaeySjfmK9vmzxpo2MOoZuLM02KKCNG2G2k-qEWDHoniLNbirtaG0ATfhiFqZ1I3zuxyRsR4I2rivBm979s34eabwXF56hMSgsZpFyJS6xHOgxmRzAA6xyeQqZRlX7W7jiom7T1LWnT73ozj-4HNd8malCbN0qFNZm-iSyza4fbKRDaSW2DQeOsg25ccYy4J4UTDFPuHeOK09FhWNk7AswqW06kEvNDLpnTruVwNHVALLx_IsAz36V2K9WroVYg-rycc-cN4okB9PfCdFfU2NqPbw6aH09jGEAflL8GVaxytQD5lHXlR6nPB9Fl16CLqRjVSKRLdjhEojujRNCtuC2P6Pg4zANOV6YY8jpL-FtXzPAajVyq5XDz7uwhALe8VMAckKvieM5teXPUQ9kDFAsqfy-ig7GkB6DyviU6cmAXLpc3msRCdLPHZ97X4e7X5ZEZpzFpL7Z5gseRMBxCtdkvjhG2dD5d0iaPanaPeEeLzQ3f2ZHMaAT-HB4CkDtNANWSAWqKxabtX3fLrqNFQvhG4FYlMUyFJCmkcN8gKLGehlJ57Dx7S--Kz5_Rh7-3aoqWsTRkezrZ_3A4Yq42DNvuR9GT1f49yNy0OuFw-LBRX6g96hQVW2R3IgrJIbP4i0bQI1BXF0051Fq6cYCh_RmAq2Fqy718UhBgdXx-atcUNQ4WUI9D3skamh3MQHYwUuoyjDJCKku4lbd5hYf0ryZieqWwuZ5j1FjG4BRo2R0UXbzFuegrorCnuJ6mNUykSUMxsY8nQz2kd-2F5B_Q7fNnhtDPVDjnZ7teZPeUOzGmcazCSAWRvGRMDK6K81jR_K7zdqAN3B8cj5cquTCWi1xB3QjxFrm2uLwlTUhwDVeV8IDufjOvjgkH2jdcAySo5HtHCHxpCvV7sXxtaZ-q8eit6_dCdqohWa3Gv9ed6KkSFpOwaqJh6nM-6g7TZX6mh6WKi0QzeZ9nSmiSc70DQsxotsRfstWG_SHJly-5obxQvE_eouHQLqpkQa8Im7iALoWBJmLyzySAWNZLO3ZuyDmpvPzkbc8GzazXaJ-fNgUbMqF-QoNB_ADLXr3uB1OslNc9qQXpguiaIWmOORM46e729ZD7nHSYqvU79eKLp_mgRJIW7bjaLIvsnQrU8SWczsPMJHYHWAkmI_OYMieBeBaSLhh4Uu_o2QEefUS-TRjdWbFiXZzgzwxUeChVHdsPjRaVVst4_09e1lhw8VZHzvau3hxpwdqBVpeJ8saKzhFFGCIMqMdvawbGC5Zgtk1aj4uB8-qMC3zhzgNUQ90Lk6foKmPGDZNA2jGLTPS9CjNvCENo4NhRG2L7paPZLLFdoa3hlu1dBTbR3Dd834wiBC3voInu7CqQX07dwWrvuOaLpxMOnux8s61ll3dJHweDvKzJ_wWwaq0IhHMBrvH6AdpqB6ACxfPAZ_T7Whu_7zQTyNAeqEuqPG_bHtQLBCHtrsTwKg37sv4wA7aymLf45g5ixC5lDRL-EoS7SZXSiAPRozf8W3si34z1vWTMA80vlJangoLP7fpaVF7ZmaFcZnu3ifsA_eYDuq7g20gFZ38Mo8du9TkTzLsCe_t15vxtZ0pfqOOccG_KqR1B_ORmvnq6_0p6QxP3yJN0LSpJElSLbyfmOd-1uJUgLyCrA8idJ6GTlw4wTqfKNm7THOtX3RLb2YqGcmprJOPcYe46cmriexE8YHNmh-44NDe-9-dZcaQpa9Lx0ZsM8F4rsRyT0MSjwLH3FIpi3qPORkuOiuSoNI-amYahisOAlnsb3sh55_iJy2gwMi-RRV8e7qlNewC_Wtl7tQxwx8-UDmOYTgJP5FE0K26GsRAsQ3_HxS_iUSTicok0zci3zmK1ZtRZPIq2UjAAjRfaxpLd1cVi13wH9gdWupTg7GdqcMlEwRGgpArx0Vfl-9qLbeTwyJ_lN_ToL_40sKlPzUKrLNgtFhBcpBoKNEzdGgYbEWTbgZFJGjiIJ7RKYZsY5QOb_lvuSRNDvTkeBj8-i-uHdh_ofqmn6xvLQQaPbVWecceWSJWk5X9lAxNxN7c6EouwttEgPDQZS8P96E7dX8yTJ-wZqzBeWNya3H7bDexNkNj3vjIt6yS1oZwQh28nr1nM98K9sSmlL0x4dimbruasalQmSEYvP_LK29c5CJ9uASsaa93FjiaVwwk8punB7t0V2ETzb_cJ8Y-rSUH9QcI-uC-rZ8IMHHx6C8Z3NeuRRt73A3ltorr1O_93LzJZfynyY748SUB5-kmNMsetCWFQQe-bZ1cpGi4g_VE_q66LLnBUTgOJwLSaMczo86dm8Bx7Fkuyxh&opi=122715837)Learn moreReplayLearn more

A number of variables are made available to parsed documents. In addition to the CGI variable set, the following variables are made available:

*
: **DOCUMENT_NAME** : The current filename.

*
: **DOCUMENT_URI** : The virtual path to this document (such as /~robm/foo.shtml).

*
: **QUERY_STRING_UNESCAPED** : The unescaped version of any search query the client sent.

*
: **DATE_LOCAL** : The current date, local time zone. Subject to the timefmt parameter to the config command.

*
: **DATE_GMT** : Same as DATE_LOCAL but in Greenwich mean time.

*
: **LAST_MODIFIED** : The last modification date of the current document. Subject to timefmt like the others.

## Bugs / Deficiencies

Does not implement the "exec" directive. Actually, I consider this neither a bug nor a deficiency, but some may.

## See Also

***[thttpd](https://linux.die.net/man/8/thttpd)** (8)* , ***[strftime](https://linux.die.net/man/3/strftime)** (3)*

## Author

Copyright © 1995 by Jef Poskanzer <[jef@acme.com](mailto:jef@acme.com)>. All rights reserved.