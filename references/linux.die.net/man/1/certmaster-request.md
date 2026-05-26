---
title: certmaster-request(1) - Linux man page
source: "https://linux.die.net/man/1/certmaster-request"
---

# certmaster-request(1) - Linux man page

## Name

certmaster-request -- requests SSL certs from a certmaster Fedora Unified Network Controller.

## Synopsis

certmaster-request [--server certmaster.example.com] [--port port] [ --wait infinite/seconds ]

## Description

FIXME: To be added later once we split this out from func.

## Api

Note: Many applications will want to use the XMLRPC API (see source) or import the Python code to request certs. For those that don't want to do that, this command line tool is available. Explore the other options if they make more sense for your application.

## EXIT_STATUS

non-zero upon failure.

## Additonal Resources

See [https://fedorahosted.org/certmaster](https://fedorahosted.org/certmaster) for more information

See also the manpages for "certmaster", and "certmaster-ca".

## Author

Various. See [https://fedorahosted.org/func](https://fedorahosted.org/func) and [https://fedorahosted.org/certmaster](https://fedorahosted.org/certmaster)