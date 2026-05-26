---
title: virt-host-validate(1) - Linux man page
source: "https://linux.die.net/man/1/virt-host-validate"
---

# virt-host-validate(1) - Linux man page

## Name

```
virt-host-validate - validate host virtualization setup
```

## Synopsis

```
virt-host-validate [OPTIONS...] [HV-TYPE]
```

## Description

This tool validates that the host is configured in a suitable way to run libvirt hypervisor drivers. If invoked without any arguments it will check support for all hypervisor drivers it is aware of. Optionally it can be given a particular hypervisor type ('qemu' or 'lxc') to restrict the checks to those relevant for that virtualization technology

## Options

"-v", "--version"

: Display the command version

"-h", "--help"
: Display the command line help

"-q", "--quiet"
: Don't display details of individual checks being performed. Only display output if a check does not pass.

## Exit Status

Upon successful validation, an exit status of 0 will be set. Upon failure a non-zero status will be set.

## Author

Daniel P. Berrange

## Bugs

Report any bugs discovered to the libvirt community via the mailing list "[http://libvirt.org/contact.html](http://libvirt.org/contact.html)" or bug tracker "[http://libvirt.org/bugs.html](http://libvirt.org/bugs.html)". Alternatively report bugs to your software distributor / vendor.

## Copyright

Copyright © 2012 by Red Hat, Inc.

## License

virt-host-validate is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE

## See Also

**[virsh](https://linux.die.net/man/1/virsh)** (1), "virt-pki-validate", "virt-xml-validate"