---
title: "dnsbltool(1): Front-end for DNS::BL - Linux man page"
source: "https://linux.die.net/man/1/dnsbltool"
---

# dnsbltool(1) - Linux man page

## Name

dnsbltool - Front-end for DNS::BL

## Synopsis

```
dnsbltool [-v] [-i|command-files...]
```

## Description

"dnsbltool" interprets and executes commands for the DNS::BL framework. Commands must be placed entirely on a single line. See DNS::BL , DNS::BL::cmds and its references for more information on command syntax and semantycs.

The **-v** option can be used to produce more verbose output, suitable for debugging. The **-i** option places "dnsbltool" in interactive mode.

## History

Sep, 2004

: Began working in the first version of the code.

## License And Warranty

This code and all accompanying software comes with NO WARRANTY . You use it at your own risk.

This code and all accompanying software can be used freely under the same terms as Perl itself.

## Author

Luis E. Mun~oz <[luismunoz@cpan.org](mailto:luismunoz@cpan.org)>

## See Also

**[perl](https://linux.die.net/man/1/perl)** (1), DNS::BL .