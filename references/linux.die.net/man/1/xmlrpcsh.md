---
title: xmlrpcsh.pl(1) - Linux man page
source: "https://linux.die.net/man/1/xmlrpcsh.pl"
---

# xmlrpcsh.pl(1) - Linux man page

## Name

XMLRPCsh.pl - Interactive shell for XMLRPC calls

## Synopsis

```
perl XMLRPCsh.pl http://betty.userland.com/RPC2
>  examples.getStateName (2)
> examples.getStateNames(1,2,3,7)
> examples.getStateList([1,9])
> examples.getStateStruct({a=>1, b=>24})
> Ctrl-D (Ctrl-Z on Windows)
```

or

```
# all parameters after uri will be executed as methods
perl XMLRPCsh.pl http://betty.userland.com/RPC2  examples.getStateName (2)
> Ctrl-D (Ctrl-Z on Windows)
```

## Description

XMLRPCsh.pl is a shell for making XMLRPC calls. It takes one parameter, endpoint (actually it will tell you about it if you try to run it). Additional commands can follow.

After that you'll be able to run any methods of XMLRPC::Lite, like autotype, readable, etc. You can run it the same way as you do it in your Perl script. You'll see output from method, result of XMLRPC call, detailed info on XMLRPC faulure or transport error.

For full list of available methods see documentation for XMLRPC::Lite.

Along with methods of XMLRPC::Lite you'll be able (and that's much more interesting) run any XMLRPC methods you know about on remote server and see processed results. You can even switch on debugging (with call something like: "on_debug(sub{print@_})") and see XMLRPC code with headers sent and recieved.

## Copyright

Copyright © 2000 Paul Kulchenko. All rights reserved.

## Author

Paul Kulchenko ([paulclinger@yahoo.com](mailto:paulclinger@yahoo.com))