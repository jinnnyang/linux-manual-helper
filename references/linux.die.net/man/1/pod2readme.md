---
title: "pod2readme(1): convert POD to README file - Linux man page"
source: "https://linux.die.net/man/1/pod2readme"
---

# pod2readme(1) - Linux man page

## Name

pod2readme - script to convert POD to README file

## Synopsis

```
pod2readme lib/Some/Module.pm
```

## Descriptions

Converts POD in the specified file to a *README* text file. If a second argument is given, it will use that as the output file and assume that is the type of file to export:

```
pod2readme Module.pm COPYING
```

If need be, this can be overridden in cases where the output file is not the same as the type, using a third argument:

```
pod2readme Module.pm Module-Install.HOWTO install
```

## See Also

Pod::Readme

## Author

Robert Rothenberg <rrwo at cpan.org>

## License

Copyright © 2005 Robert Rothenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.