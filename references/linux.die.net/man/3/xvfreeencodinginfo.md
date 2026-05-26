---
title: "xvfreeencodinginfo(3): free encoding info - Linux man page"
source: "https://linux.die.net/man/3/xvfreeencodinginfo"
---

# xvfreeencodinginfo(3) - Linux man page

## Name

XvFreeEncodingInfo - free encoding information

## Synopsis

**void XvFreeEncodingInfo(XvEncodingInfo *** *p_encoding_info* **);**

## Arguments

*p_encoding_info*
: Pointer to where the encoding information is located.

## Description

***XvFreeEncodingInfo** (3)* frees encoding information that was returned by ***[xvqueryencodings](https://linux.die.net/man/3/xvqueryencodings)** (3)* . The data structure used for encoding information is defined in the reference page for ***[xvqueryencodings](https://linux.die.net/man/3/xvqueryencodings)** (3)* .

## See Also

***[xvqueryencodings](https://linux.die.net/man/3/xvqueryencodings)** (3)*

## Referenced By

**[xvfreeadaptorinfo](https://linux.die.net/man/3/xvfreeadaptorinfo)** (3)