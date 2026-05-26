---
title: "tpage(1): Process templates from - Linux man page"
source: "https://linux.die.net/man/1/tpage"
---

# tpage(1) - Linux man page

## Name

Template::Tools::tpage - Process templates from command line

## Usage

```
tpage [ --define var=value ]  file (s)
```

## Description

The **tpage** script is a simple wrapper around the Template Toolkit processor. Files specified by name on the command line are processed in turn by the template processor and the resulting output is sent to STDOUT and can be redirected accordingly. e.g.

```
tpage myfile > myfile.out
tpage header myfile footer > myfile.html
```

If no file names are specified on the command line then **tpage** will read STDIN for input.

The "--define" option can be used to set the values of template variables. e.g.

```
tpage --define author="Andy Wardley" skeleton.pm > MyModule.pm
```

See Template for general information about the Perl Template Toolkit and the template language and features.

## Author

Andy Wardley <[abw@wardley.org](mailto:abw@wardley.org)>

<[http://wardley.org/](http://wardley.org/)>

## Version

2.68, distributed as part of the Template Toolkit version 2.19, released on 27 April 2007.

## Copyright

```
Copyright © 1996-2007 Andy Wardley.  All Rights Reserved.
```

This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

## See Also

ttree