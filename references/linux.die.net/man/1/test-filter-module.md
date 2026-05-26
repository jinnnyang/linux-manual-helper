---
title: test-filter-module(1) - Linux man page
source: "https://linux.die.net/man/1/test-filter-module"
---

# test-filter-module(1) - Linux man page

## Name

test-filter-module - A tester for Courier::Filter modules

## Version

0.17

## Synopsis

**test-filter-module** *module* [ *options* ] *message* [+ *control* ...] [...]

## Description

This is a tester for **Courier::Filter** modules. It sets up the specified Courier::Filter::Module:: *module* filter module, using any supplied *options* , and then queries the filter module for consideration of the given *message* file and zero or more *control* files. More than one message/control files tuple may also be specified, in which case the filter module is applied to each message and its respective control **file** (s). Filter module options must be specified in the format - *option* = *expr* , where *expr* may be any valid Perl expression.

## Examples

**test-filter-module** DNSBL -zones='["bl.foo.org", "bl.bar.org"]' test.rfc2822 +test.control

: Applies the Courier::Filter::Module::DNSBL filter module to the *test.rfc2822* / *test.control* message/control file tuple (taking the sending machine's IP address from the control file), using the blacklist DNS zones "bl.foo.org" and "bl.bar.org".

## See Also

Courier::Filter::Overview, Courier::Filter

For AVAILABILITY , SUPPORT , and LICENSE information, see Courier::Filter::Overview.

## Author

Julian Mehnle <[julian@mehnle.net](mailto:julian@mehnle.net)>