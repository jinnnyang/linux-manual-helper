---
title: "cherokee(1): Cherokee Web Server - Linux man page"
source: "https://linux.die.net/man/1/cherokee"
---

# cherokee(1) - Linux man page

## Name

cherokee - Cherokee Web Server

## Synopsis

**cherokee [options]**

## Description

**cherokee** is an extremely fast, flexible and embeddable web server.

## Options

This command will launch the Cherokee webserver. It accepts the following options:

**-h, --help**
: Prints a brief help message and terminates execution

**-V, --version**
: Prints Cherokee's version and terminates execution

**-t, --test**
: Perform a sanity check on the configuration file. The server will not run.

**-d, --detach**
: Launches the server as a background process (default behaviour is to stay attached to the controlling terminal).

**-C<PATH>, --config=<PATH>**
: Specifies an alternative path for the configuration file to use instead of the default cherokee.conf

**-p<PORT>, --port=<PORT>**
: TCP port number to which the server will listen.

**-r<PATH>, --documentroot=<PATH>**
: Launches a server exposing statically the specified directory. When launched with -r, the configuration file is ignored, and the Cherokee instance runs with its default values.

**-i, --print-server-info**
: Print server technical information.

**-v, --valgrind**
: Execute the worker process under Valgrind. Used only for development and troubleshooting purposes.

## Signals

The following signals are supported by Cherokee:

**SIGHUP** , Restarts the server gracefully
**SIGUSR1** , Restarts the server closing all the opened connections
**SIGUSR2** , Reopens the log files
**SIGTERM** , Exits

## Bugs

### Bug reports

I would appreciate hearing of any problems you have with Cherokee. I would also like to hear from you if you have successfully used Cherokee, especially if you are using it for a distribution.

Report bugs to ***[http://bugs.cherokee-project.com](http://bugs.cherokee-project.com/)***

There is a mailing list for discussion among Cherokee users and for announcements of new and test versions. To join, send a message to [cherokee-admin@cherokee-project.com](mailto:cherokee-admin@cherokee-project.com) with the line:

**subscribe cherokee**

in the body of the message. The submission address is [cherokee@cherokee-project.com](mailto:cherokee@cherokee-project.com).

## See Also

Cherokee can be run either with this command or ***[cherokee-worker](https://linux.die.net/man/1/cherokee-worker)** (1)* . This last option is discouraged if you are not developing though. Note that, for most systems, a startup/shutdown script such as /etc/init.d/cherokee is provided and will probably be the most convenient invocation method.

## Author

Alvaro Lopez Ortega <[alvaro@alobbs.com](mailto:alvaro@alobbs.com)>.

This manpage is maintainted by Taher Shihadeh <[taher@unixwars.com](mailto:taher@unixwars.com)>.

## Referenced By

**[cherokee-admin](https://linux.die.net/man/1/cherokee-admin)** (1), **[cherokee-admin-launcher](https://linux.die.net/man/1/cherokee-admin-launcher)** (1), **[cherokee-config](https://linux.die.net/man/1/cherokee-config)** (1), **[cherokee-tweak](https://linux.die.net/man/1/cherokee-tweak)** (1)