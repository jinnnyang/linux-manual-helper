---
title: "scandeps.pl(1): Scan file prerequisites - Linux man pagetemu"
source: "https://linux.die.net/man/1/scandeps.pl"
---

# scandeps.pl(1) - Linux man page

## Name

scandeps.pl - Scan file prerequisites

## Synopsis

```
% scandeps.pl *.pm          # Print PREREQ_PM section for *.pm
% scandeps.pl -e 'STRING'   # Scan an one-liner
% scandeps.pl -B *.pm       # Include core modules
% scandeps.pl -V *.pm       # Show autoload/shared/data files
% scandeps.pl -R *.pm       # Don't recurse
% scandeps.pl -C CACHEFILE  # use CACHEFILE to cache dependencies
```

## Description

*scandeps.pl* is a simple-minded utility that prints out the "PREREQ_PM" section needed by modules.

If you have **CPANPLUS** installed, modules that are part of an earlier module's distribution with be denoted with "S"; modules without a distribution name on CPAN are marked with "?".

Also, if the "-B" option is specified, module belongs to a perl distribution on CPAN (and thus uninstallable by "CPAN.pm" or "CPANPLUS.pm") are marked with "C".

Finally, modules that has loadable shared object files (usually needing a compiler to install) are marked with "X"; with the "-V" flag, those files (and all other files found) will be listed before the main output. Additionally, all module files that the scanned code depends on but were not found (and thus not scanned recursively) are listed. These may include genuinely missing modules or false positives. That means, modules your code does not depend on (on this particular platform) but that were picked up by the heuristic anyway.

## Options

-e STRING

: Scan *STRING* as a string containing perl code.

-c

Compiles the code and inspects its %INC, in addition to static scanning.

-x

Executes the code and inspects its %INC, in addition to static scanning.

-B

Include core modules in the output and the recursive search list.

-R

Only show dependencies found in the files listed and do not recurse.

-V

Verbose mode: Output all files found during the process; show dependencies between modules and availability.
Additionally, warns of any missing dependencies. If you find missing dependencies that aren't really dependencies, you have probably found false positives.
-C CACHEFILE
: Use CACHEFILE to speed up the scanning process by caching dependencies. Creates CACHEFILE if it does not exist yet.

## See Also

Module::ScanDeps, CPANPLUS::Backend, PAR

## Acknowledgments

Simon Cozens, for suggesting this script to be written.

## Authors

Audrey Tang <[autrijus@autrijus.org](mailto:autrijus@autrijus.org)>

## Copyright

Copyright 2003, 2004, 2005, 2006 by Audrey Tang <[autrijus@autrijus.org](mailto:autrijus@autrijus.org)>.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See <[http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)>

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENlYu7OwdQZBMeBZDepOfbQ&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSfI1gh9lPO1iW8KO1NVzwSg_l5wbp93d-bMjc_eAU8hA5Qk036tvyH_a7wPkx0RMqLYajZhaqyDI9Z1FwvqnAwjJn3wQ)