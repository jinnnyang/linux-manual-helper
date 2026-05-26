---
title: "cmsd(8): Cluster Management Services daemon - Linux man page"
source: "https://linux.die.net/man/8/cmsd"
---

# cmsd(8) - Linux man page

## Name

cmsd - Cluster Management Services daemon

## Synopsis

```
cmsd  [ options ]  -c   configfile
```

## Description

The **cmsd** daemon provides cluster services to xrootd data servers. Usage synopsis can be displayed by typing " **cmsd -h** ". Complete HTML documentation can be found at

[http://xrootd.org/doc/prod/cms_config.htm](http://xrootd.org/doc/prod/cms_config.htm)

## Notes

Documentation for all components associated with **cmsd** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Configuration errors yield an error message and a non-zero exit status. The program never exits upon success. Use the kill command or "/etc/init.d/cmsd stop" to terminate the program.

## License

License terms can be displayed by typing " **cmsd -H** ".

## Support Level

The **cmsd** daemon is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)