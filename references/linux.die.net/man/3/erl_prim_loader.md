---
title: "erl_prim_loader(3): Low Level Erlang Loader - Linux man pagetemu"
source: "https://linux.die.net/man/3/erl_prim_loader"
---

# erl_prim_loader(3) - Linux man page

## Name

erl_prim_loader - Low Level Erlang Loader

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELZgjnkKRLobm_tERenrLe8&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTiFVty-yzbYVDB21bkwKJufDPzPqcIXCNXNkvJwseOXoHUt_ZxldUXX05zTBopfK3Amfv-dHcDyExG994y_UwowGrIVg)

*erl_prim_loader* is used to load all Erlang modules into the system. The start script is also fetched with this low level loader.

*erl_prim_loader* knows about the environment and how to fetch modules. The loader could, for example, fetch files using the file system (with absolute file names as input), or a database (where the binary format of a module is stored).

The *-loader Loader* command line flag can be used to choose the method used by the *erl_prim_loader* . Two *Loader* methods are supported by the Erlang runtime system: *efile* and *inet* . If another loader is required, then it has to be implemented by the user. The *Loader* provided by the user must fulfill the protocol defined below, and it is started with the *erl_prim_loader* by evaluating *open_port({spawn,Loader},[binary])* .

> Warning:

The support for loading of code from archive files is experimental. The sole purpose of releasing it before it is ready is to obtain early feedback. The file format, semantics, interfaces etc. may be changed in a future release. The functions *list_dir/1* and *read_file_info/1* as well as

the flag *-loader_debug* are also experimental

## Data Types

```
host() = atom()
```

## Exports

```
start(Id, Loader, Hosts) -> {ok, Pid} | {error, What}
```

> Types:
> : 
>   Id = term()  
>   Loader = atom() | string()  
>   Hosts = Host | [Host]  
>   Host = **host()**  
>   Pid = pid()  
>   What = term()

> Starts the Erlang low level loader. This function is called by the *init* process (and module). The *init* process reads the command line flags *-id Id* , *-loader Loader* , and *-hosts Hosts* . These are the arguments supplied to the *start/3* function.
> 
> If *-loader* is not given, the default loader is *efile* which tells the system to read from the file system.
> 
> If *-loader* is *inet* , the *-id Id* , *-hosts Hosts* , and *-setcookie Cookie* flags must also be supplied. *Hosts* identifies hosts which this node can contact in order to load modules. One Erlang runtime system with a *erl_boot_server* process must be started on each of hosts given in *Hosts* in order to answer the requests. See *****[erl_boot_server](https://linux.die.net/man/3/erl_boot_server)** (3)*** .
> 
> If *-loader* is something else, the given port program is started. The port program is supposed to follow the protocol specified below.

```
get_file(Filename) -> {ok, Bin, FullName} | error
```

> Types:
> : 
>   Filename = atom() | string()  
>   Bin = binary()  
>   FullName = string()

> This function fetches a file using the low level loader. *Filename* is either an absolute file name or just the name of the file, for example *"lists.beam"* . If an internal path is set to the loader, this path is used to find the file. If a user supplied loader is used, the path can be stripped off if it is obsolete, and the loader does not use a path. *FullName* is the complete name of the fetched file. *Bin* is the contents of the file as a binary.
> 
> The *Filename* can also be a file in an archive. For example *$OTPROOT/lib/mnesia-4.4.7.ez/mnesia-4.4.7/ebin/mnesia.beam* . See *****[code](https://linux.die.net/man/3/code)** (3)*** about archive files.

```
get_path() -> {ok, Path}
```

> Types:
> : 
>   Path = [Dir :: string()]

> This function gets the path set in the loader. The path is set by the *init* process according to information found in the start script.

```
list_dir(Dir) -> {ok, Filenames} | error
```

> Types:
> : 
>   Dir = string()  
>   Filenames = [Filename :: string()]

> Lists all the files in a directory. Returns *{ok, Filenames}* if successful. Otherwise, it returns *error* . *Filenames* is a list of the names of all the files in the directory. The names are not sorted.
> 
> The *Dir* can also be a directory in an archive. For example *$OTPROOT/lib/mnesia-4.4.7.ez/mnesia-4.4.7/ebin* . See *****[code](https://linux.die.net/man/3/code)** (3)*** about archive files.

```
read_file_info(Filename) -> {ok, FileInfo} | error
```

> Types:
> : 
>   Filename = string()  
>   FileInfo = **file:file_info()**

> Retrieves information about a file. Returns *{ok, FileInfo}* if successful, otherwise *error* . *FileInfo* is a record *file_info* , defined in the Kernel include file *file.hrl* . Include the following directive in the module from which the function is called:
> 
> ```
> -include_lib("kernel/include/file.hrl").
> ```
> 
> See *****[file](https://linux.die.net/man/3/file)** (3)*** for more info about the record *file_info* .
> 
> The *Filename* can also be a file in an archive. For example *$OTPROOT/lib/mnesia-4.4.7.ez/mnesia-4.4.7/ebin/mnesia* . See *****[code](https://linux.die.net/man/3/code)** (3)*** about archive files.

```
set_path(Path) -> ok
```

> Types:
> : 
>   Path = [Dir :: string()]

> This function sets the path of the loader if *init* interprets a *path* command in the start script.

## Protocol

The following protocol must be followed if a user provided loader port program is used. The *Loader* port program is started with the command *open_port({spawn,Loader},[binary])* . The protocol is as follows:

```
Function          Send               Receive
-------------------------------------------------------------
get_file          [102 | FileName]   [121 | BinaryFile] (on success)
                                     [122]              (failure)
stop              eof                terminate
```

## Command Line Flags

The *erl_prim_loader* module interprets the following command line flags:

> *-loader Loader* :
> : Specifies the name of the loader used by *erl_prim_loader* . *Loader* can be *efile* (use the local file system), or *inet* (load using the *boot_server* on another Erlang node). If *Loader* is user defined, the defined *Loader* port program is started.
> 
> If the *-loader* flag is omitted, it defaults to *efile* .

*-loader_debug* :
: Makes the *efile* loader write some debug information, such as the reason for failures, while it handles files.

*-hosts Hosts* :
: Specifies which other Erlang nodes the *inet* loader can use. This flag is mandatory if the *-loader inet* flag is present. On each host, there must be on Erlang node with the *erl_boot_server* which handles the load requests. *Hosts* is a list of IP addresses (hostnames are not acceptable).

*-id Id* :
: Specifies the identity of the Erlang runtime system. If the system runs as a distributed node, *Id* must be identical to the name supplied with the *-sname* or *-name* distribution flags.

*-setcookie Cookie* :
: Specifies the cookie of the Erlang runtime system. This flag is mandatory if the *-loader inet* flag is present.

## See Also

*****[init](https://linux.die.net/man/3/init)** (3)*** , *****[erl_boot_server](https://linux.die.net/man/3/erl_boot_server)** (3)***

## Referenced By

**[erl](https://linux.die.net/man/1/erl)** (1), **[erl_prim_loader_stub](https://linux.die.net/man/3/erl_prim_loader_stub)** (3)