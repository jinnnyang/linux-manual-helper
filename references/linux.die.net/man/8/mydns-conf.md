---
title: "mydns-conf(8): Sets up MyDNS service - Linux man page"
source: "https://linux.die.net/man/8/mydns-conf"
---

# mydns-conf(8) - Linux man page

## Name

mydns-conf - Sets up a MyDNS service

## Synopsis

**mydns-conf** *logacct D*

## Description

**mydns-conf** creates a service directory *D* that runs **[mydns](https://linux.die.net/man/8/mydns)** (8). The name *D* must start with a slash and must not contain any special characters. Normally *D* is */etc/mydns* .

You can run the service under **svscan** (8) by creating a symbolic link in the **svscan** (8) directory:

ln -s *D* /service

The service will start within five seconds, and will be restarted upon reboot. You can use **svc** (8) to control the service.

**mydns-conf** creates an automatically rotated log directory in *D* /log/main. The logs are owned by *logacct* . The corresponding **multilog** (8) processes run under the uid and gid of *logacct* . The name *logacct* must not contain any special characters.

## Author

Don Moore <[bboy@bboy.net](mailto:bboy@bboy.net)> Howard Wilkinson <[howard@cohtech.com](mailto:howard@cohtech.com)>

## Homepage

[http://mydns.bboy.net](http://mydns.bboy.net/)

## See Also

**[mydns](https://linux.die.net/man/8/mydns)** (8), **[mydns.conf](https://linux.die.net/man/5/mydns.conf)** (5), **[mydnsexport](https://linux.die.net/man/8/mydnsexport)** (8), **[mydnsimport](https://linux.die.net/man/8/mydnsimport)** (8), **svscan** (8), **svc** (8), **multilog** (8)