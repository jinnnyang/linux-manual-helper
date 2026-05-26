---
title: "xrootd(8): eXtended ROOT daemon - Linux man page"
source: "https://linux.die.net/man/8/xrootd"
---

# xrootd(8) - Linux man page

## Name

xrootd - eXtended ROOT daemon

## Synopsis

```
xrootd  [ options ] [ exports ]
```

## Description

The **xrootd** daemon provides LAN/WAN access to data in stand-alone nodes, clustered nodes, as well as globally federated clusters. Usage synopsis can be displayed by typing " **xrootd -h** ". Complete HTML documentation can be found at

[http://xrootd.org/doc/prod/xrd_config.htm](http://xrootd.org/doc/prod/xrd_config.htm)

## Notes

Documentation for all components associated with **xrootd** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or "/etc/init.d/xrootd stop" to terminate the program.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **xrootd** daemon is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)