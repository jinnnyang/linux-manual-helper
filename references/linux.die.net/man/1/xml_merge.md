---
title: xml_merge(1) - Linux man page
source: "https://linux.die.net/man/1/xml_merge"
---

# xml_merge(1) - Linux man page

## Name

```
xml_merge - merge back XML files split with C<xml_split>
```

## Description

"xml_merge" takes several xml files that have been split using "xml_split" and recreates a single file.

## Options

-o <output_file>

: unless this option is used the program output goes to STDOUT

-i

the files use XInclude instead of processing instructions (they were created using the "-i" option in "xml_split")

-v

verbose output

-V

outputs version and exit

-h

short help

-m

man (requires pod2text to be in the path)

## Examples

```
xml_merge foo-00.xml             # output to stdout
xml_merge -o foo.xml foo-00.xml  # output to foo.xml
```

## See Also

XML::Twig, xml_split

## TODO/BUGS

## Author

Michel Rodriguez <[mirod@cpan.org](mailto:mirod@cpan.org)>

## License

This tool is free software; you can redistribute it and/or modify it under the same terms as Perl itself.