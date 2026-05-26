---
title: virt-pki-validate(1) - Linux man page
source: "https://linux.die.net/man/1/virt-pki-validate"
---

# virt-pki-validate(1) - Linux man page

## Name

```
virt-pki-validate - validate libvirt PKI files are configured correctly
```

## Synopsis

```
virt-pki-validate
```

## Description

This tool validates that the necessary PKI files are configured for a secure libvirt server or client using the TLS encryption protocol. It will report any missing certificate or key files on the host. It should be run as root to ensure it can read all the necessary files

## Exit Status

Upon successful validation, an exit status of 0 will be set. Upon failure a non-zero status will be set.

## Author

Richard Jones

## Bugs

Report any bugs discovered to the libvirt community via the mailing list "[http://libvirt.org/contact.html](http://libvirt.org/contact.html)" or bug tracker "[http://libvirt.org/bugs.html](http://libvirt.org/bugs.html)". Alternatively report bugs to your software distributor / vendor.

## Copyright

Copyright © 2006-2012 by Red Hat, Inc.

## License

virt-pki-validate is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE

## See Also

**[virsh](https://linux.die.net/man/1/virsh)** (1), online PKI setup instructions "[http://libvirt.org/remote.html](http://libvirt.org/remote.html)"