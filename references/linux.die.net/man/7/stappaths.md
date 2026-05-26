---
title: "stappaths(7): systemtap configurable file paths - Linux man page"
source: "https://linux.die.net/man/7/stappaths"
---

# stappaths(7) - Linux man page

## Name

stappaths - systemtap configurable file paths

## Description

This manual page was generated on 2013-02-22 for systemtap 1.8. The following section will list the main paths in systemtap that are important to know and may be required to reference.

Tapset Path: /usr/share/systemtap/tapset/
: Systemtap data directory for the standard probe-alias / function library, unless overridden by the *SYSTEMTAP_TAPSET* environment variable or the *XDG_DATA_DIRS* environment variable. These are described in the **stapprobes** (3stap), *probe::** (3stap), and *function::** (3stap) manual pages.

Runtime Path: /usr/share/systemtap/runtime/
: The runtime sources, unless overridden by the *SYSTEMTAP_RUNTIME* environment variable.

Staprun Path: /usr/bin/staprun
: The auxiliary program supervising module loading, interaction, and unloading.

Stapio Path: /usr/libexec/systemtap/stapio
: The Systemtap module input and output handler.

sdt.h Path: /usr/include/sys/sdt.h
Kernel debuginfo Path: /usr/lib/debug/lib/modules/$(uname -r)/
: The location of kernel debugging information when packaged into the *kernel-debuginfo* RPM, unless overridden by the *SYSTEMTAP_DEBUGINFO_PATH* environment variable. The default value for this variable is *+:.debug:/usr/lib/debug:build* directory of which various subdirectories will be searched for finding debuginfo for the kernel, kernel modules, and user-space binaries. By default, systemtap will also look for vmlinux in these locations:
: 
  ```
  /boot/vmlinux-'uname -r'
  /lib/modules/'uname -r'/vmlinux
  /lib/modules/'uname -r'/vmlinux.debug
  /lib/modules/'uname -r'/build/vmlinux
  /lib/modules/'uname -r'/.debug/vmlinux.debug
  /usr/lib/debug/lib/modules/'uname -r'/vmlinux.debug
  /var/cache/abrt-di/usr/debug/lib/modules/'uname -r'/
  /var/cache/abrt-di/usr/lib/debug/lib/modules/'uname -r'/vmlinux.debug
  ```
: Corresponding source files are usually located under /usr/src/debug/. Further file information on user-space applications can be determined per-basis using rpm -ql <package>-debuginfo. For supported user-space applications information please visit the systemtap wiki.

$HOME/.systemtap
: Systemtap data directory for cached systemtap files, unless overridden by the *SYSTEMTAP_DIR* environment variable.

/tmp/stapXXXXXX
: Temporary directory for systemtap files, including translated C code and kernel object.

/lib/modules/VERSION/build
: The location of kernel module building infrastructure.

/usr/share/doc/systemtap*/examples
: Examples with greater detail can be found here. Each example comes with a .txt or .meta file explaining what the example, sample or demo does and how it is ordinarily run.

$SYSTEMTAP_DIR/ssl/server
: User's server-side SSL certificate database. If SYSTEMTAP_DIR is not set, the default is $HOME/.systemtap.

$SYSTEMTAP_DIR/ssl/client
: User's private client-side SSL certificate database. If SYSTEMTAP_DIR is not set, the default is $HOME/.systemtap.

/etc/systemtap/ssl/client
: Global client-side SSL certificate database.

/etc/systemtap/staprun/
: *staprun* 's trusted signer certificate database.

/etc/sysconfig/stap-server/
: stap-server service global configuration file.

/etc/stap-server/conf.d/*.conf
: stap-server service configuration files for default servers.

/var/run/stap-server/
: stap-server service default location of status files for running servers.

/var/log/stap-server/log
: stap-server service default log file.

## Files

*/usr/share/systemtap/tapset*

## See Also

**stapprobes** (3stap), **[staprun](https://linux.die.net/man/8/staprun)** (8), **stapvars** (3stap), **stapex** (3stap), **[stap-server](https://linux.die.net/man/8/stap-server)** (8), **[awk](https://linux.die.net/man/1/awk)** (1), **[gdb](https://linux.die.net/man/1/gdb)** (1)

## Bugs

Use the Bugzilla link of the project web page or our mailing list. **[http://sourceware.org/systemtap/](http://sourceware.org/systemtap/)** , **<[systemtap@sourceware.org](mailto:systemtap@sourceware.org)>** .

## Referenced By

**[dtrace](https://linux.die.net/man/1/dtrace)** (1), **[stap](https://linux.die.net/man/1/stap)** (1), **[stap-authorize-server-cert](https://linux.die.net/man/8/stap-authorize-server-cert)** (8), **[stap-client](https://linux.die.net/man/8/stap-client)** (8), **[stap-merge](https://linux.die.net/man/1/stap-merge)** (1), **[stapex](https://linux.die.net/man/3/stapex)** (3), **[stapfuncs](https://linux.die.net/man/3/stapfuncs)** (3), **[stapvars](https://linux.die.net/man/3/stapvars)** (3)