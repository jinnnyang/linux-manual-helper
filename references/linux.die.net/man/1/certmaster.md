---
title: certmaster(1) - Linux man page
source: "https://linux.die.net/man/1/certmaster"
---

# certmaster(1) - Linux man page

## Name

certmaster -- hands out certificates to programs that want them, like certmaster-request or users of the certmaster API

## Synopsis

certmaster (it's a daemon and takes no arguments)

## Description

See [https://fedorahosted.org/certmaster](https://fedorahosted.org/certmaster)

Certmaster is a daemon that runs on a "master" machine to hand out certificates to machines that want them. Certificates can then be used by applications like func.

Certmaster is configured by /etc/certmaster/certmaster.conf

## Additonal Resources

See [https://fedorahosted.org/certmaster/](https://fedorahosted.org/certmaster/). It's a Wiki. See also See also the manpages for "certmaster-request" and "certmaster-ca".

## Author

Various. See [https://fedorahosted.org/certmaster](https://fedorahosted.org/certmaster) and [https://fedorahosted.org/func](https://fedorahosted.org/func)

## Referenced By

**[funcd](https://linux.die.net/man/1/funcd)** (1)