---
title: "xrootdfs(1): xrootd FUSE file system daemon - Linux man page"
source: "https://linux.die.net/man/1/xrootdfs"
---

# xrootdfs(1) - Linux man page

## Name

xrootdfsd - xrootd FUSE file system daemon

## Synopsis

```
xrootdfsd  [ options ]  parameters
```

## Description

The **xrootdfsd** daemon provides a file system view of an xrootd cluster using FUSE. Usage synopsis can be displayed by typing " **xrootdfsd -h** ". Short documentation can be found in a README file in the src/XrdFfs source directory.

## Notes

Documentation for all components associated with **xrootdfsd** can be found at [http://xrootd.org/docs.html](http://xrootd.org/docs.html)

## Diagnostics

Errors yield an error message and a non-zero exit status. The program never exits upon success. Use the umount command to terminate the program.

## License

License terms can be displayed by typing " **xrootd -H** ".

## Support Level

The **xrootdfsd** daemon is supported by the xrootd collaboration. Contact information can be found at

[http://xrootd.org/contact.html](http://xrootd.org/contact.html)