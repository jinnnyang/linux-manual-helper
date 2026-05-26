---
title: stubmaker.pl(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/stubmaker.pl"
---

# stubmaker.pl(1) - Linux man page

## Name

stubmaker.pl - Generates client stubs from a WSDL file.

## Options

-d <dirname>

: Specifies the directory you wish to output the files to. The directory must already exist.

-v

Turns on "verbose" output during the code stub generation process. To be honest, there is not much the program outputs, but if you must see something output to the console, then this fits the bill.
--help
: Outputs a short help message.

--version
: Outputs the current version of stubmaker.pl.

## Stub Files

**STUB SUBROUTINES**

The "class" or "package" created by stubmaker.pl is actually a sub-class of the core SOAP::Lite object. As a result, all methods one can call upon SOAP::Lite one can also call upon generated stubs.

For example, suppose you wanted to obtain readable output from the generated stub, then simply call **readable** (1) on the stub's instance. See the example below.

The following subroutines are unique to generated stub classes, and help the user control and configure the stub class.
want_som(boolean)
: When set to 1, SOAP::Lite will return SOAP::SOM objects to the user upon invoking a method on a remote service. This is very helpful when you need to check to see if the return value is a SOAP::Fault or not. When set to 0, SOAP::Lite will return the return value of the method.

## Examples

**Invoking stubmaker.pl from the command line**

> perl stubmaker.pl [http://www.xmethods.net/sd/StockQuoteService.wsdl](http://www.xmethods.net/sd/StockQuoteService.wsdl) Or: > perl "-MStockQuoteService qw(:all)" -le "print getQuote(' MSFT ')"

**Working with stub classes**

Command line: > perl stubmaker.pl http://ws1.api.re2.yahoo.com/ws/soap-demo/full.wsdl

File: echo.pl > use full; > use SOAP::Lite +trace => qw( debug ); > my $f = new full; > $f-> **use_prefix** (0); > $f-> **readable** (1); > $f-> **want_som** (1); > $som = $f->echoViaBase64("foo");

## Copyright

Copyright © 2000-2005 Paul Kulchenko. All rights reserved.

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJXyftDuiZh1GQqYhUaruR0&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSQeKTzMYqSFwbA6QdfolK7Fx2Mk9D0kIesYGgXX2kdz1Y2WYIrYouEe3CjMFYIhjWDgYU8Sny90RMmIjxmgod_KHkHSg)