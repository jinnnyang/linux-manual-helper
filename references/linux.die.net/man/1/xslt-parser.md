---
title: "xslt-parser(1): XSLT transformations - Linux man page"
source: "https://linux.die.net/man/1/xslt-parser"
---

# xslt-parser(1) - Linux man page

## Name

xslt-parser - XSLT transformations

## Synopsis

xslt-parser [options] <project>

## Description

xslt-parser performs stylesheet transformations.

When given a project name, it appends '.xsl' for the XSLT stylesheet and '.xml' for the XML file to apply the stylesheet to and performs the transformation using the XML::XSLT perl module.

## Options

-c

Pass through HTML::Clean. You must have HTML::Clean installed.

-d

Turns debugging on. This can produce a lot of noise.

-n

NoWeb. You can use xslt-parser as a CGI script. With this option, it will not output the headers that are usually needed.
-s <file>
: Specify a seperate different stylesheet. Usually, xslt-parser will simply append '.xsl' to the project name to get the stylesheet. A different stylesheet can be specified using this option.

## Authors

Geert Josten <[gjosten@sci.kun.nl](mailto:gjosten@sci.kun.nl)>, Mark A. Hershberger <[mah@everybody.org](mailto:mah@everybody.org)>

## See Also

XML::XSLT

The w3.org XSLT recommendation at <[http://www.w3.org/TR/xslt](http://www.w3.org/TR/xslt)>

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 48:
: You forgot a '=back' before '=head1'