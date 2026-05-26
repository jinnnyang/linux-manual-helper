---
title: sane-as6e(5) - Linux man page
source: "https://linux.die.net/man/5/sane-as6e"
---

# sane-as6e(5) - Linux man page

## Name

sane-as6e - SANE backend for using the Artec AS6E parallel port interface scanner.

## Description

The **sane-as6e** library implements a SANE (Scanner Access Now Easy) backend that provides access to Artec AS6E flatbed scanner. **It requires the as6edriver program in order to operate.** The as6edriver program is **not** included with the SANE package. It can be found at ***[http://as6edriver.sourceforge.net](http://as6edriver.sourceforge.net/).*** See the as6edriver documentation for technical information.

The *as6edriver* program must be in the path for executables ($PATH). Especially if you run *saned* (the SANE network scanning daemon), take care to setup the path for *inetd* or *xinetd* correctly or place the program in a directory that is in the path.

## Files

**as6edriver** - driver program that controls the scanner.

## See Also

***[sane](https://linux.die.net/man/7/sane)** (7)* , ***as6edriver** (5)* , ***[saned](https://linux.die.net/man/8/saned)** (8)* , ***[http://as6edriver.sourceforge.net](http://as6edriver.sourceforge.net/)***

## Author

Eugene S. Weiss

## Email-contact

[yossarian@users.sourceforge.net](mailto:yossarian@users.sourceforge.net)