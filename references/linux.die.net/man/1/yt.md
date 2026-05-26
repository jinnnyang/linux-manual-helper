---
title: "yt(1): YAML Tester for Perl Implementations - Linux man pageTemu"
source: "https://linux.die.net/man/1/yt"
---

# yt(1) - Linux man page

## Name

yt - YAML Tester for Perl Implementations

## Synopsis

```
# Run tests with yt
> yt
> yt -MYAML::Syck
> yt -MYAML::Tiny -v dump.t load.t

# List the yt tests
> yt --list

# Run benchmarks against the various YAML modules
> yt --benchmark
> yt --benchmark -r5000   # Run 5000 times
> yt --benchmark YAML::Syck YAML::LibYAML   # Compare two modules

# Show the version of yt, YAML::Tests and the YAML modules on your system
> yt --version
```

## Description

This command line tool, "yt", can be used to run the entire YAML-Tests suite against a particular Perl YAML implementation.

"yt" is basically a wrapper around "prove". As such, it accepts and passes along "prove" command line options. The main difference is that it knows where the YAML-Tests live and how to set up the environment to run them.

## Environment Variables

"yt" relies on two environment variables:

PERL_YAML_TESTS_BASE
: 
  This variable should be set to the absolute pathname of the directory containing the contents of the YAML-Tests module distribution.
  
  You can get YAML-Tests from CPAN or its SVN repository:
  
  ```
  http://svn.kwiki.org/ingy/YAML-Tests/
  ```

PERL_YAML_TESTS_MODULE
: 
  This variable conatins the name of the Perl YAML module you want to test. It can be set as an environment variable, but is normally passed to "yt" by the "-M" flag:
  
  ```
  yt -MYAML::Syck
  ```

## Author

Ingy dA~Xt Net <[ingy@cpan.org](mailto:ingy@cpan.org)>

## Copyright

Copyright © 2007. Ingy dA~Xt Net. All rights reserved.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See [http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPVInAUIPQNT2HXjcLBZ0JA&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png) -57%  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![](https://aimg.kwcdn.com/upload_aimg/material_res/706084cb-d18c-446d-af62-5712c360a051.png.slim.png)  ![](https://aimg.kwcdn.com/upload_aimg/material_res/b456e8e7-65d1-4a3e-92ec-a7206e59d00f.png.slim.png)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTfy2MKcNjri-6f7aJr5Z1QNYEgacdT068V8aVSxeiLF7mW5wiwBWPknHUTyC65qexJRzh6X6LWrsdMDfp7LpDWvaykow)