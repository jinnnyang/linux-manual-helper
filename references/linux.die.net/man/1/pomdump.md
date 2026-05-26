---
title: pomdump(1) - Linux man page
source: "https://linux.die.net/man/1/pomdump"
---

# pomdump(1) - Linux man page

## Name

pomdump - dump the POM parse tree for a POD document

## Synopsis

```
pomdump MyFile.pm
```

## Description

This script uses Pod::POM to parse a Pod document and then invokes the dump method on the top level node, resulting in a visualization of the structure of the POD document (the parse tree).

## Author

Andrew Ford <[A.Ford@ford-mason.co.uk](mailto:A.Ford@ford-mason.co.uk)>

## Version

This is version 0.1 of pomdump.

## Copyright

Copyright © 2009 Andrew Ford. All Rights Reserved.

This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

## See Also

For further information please see Pod::POM.