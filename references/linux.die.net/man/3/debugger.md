---
title: "debugger(3): Erlang Debugger - Linux man page"
source: "https://linux.die.net/man/3/debugger"
---

# debugger(3) - Linux man page

## Name

debugger - Erlang Debugger

## Description

Erlang Debugger for debugging and testing of Erlang programs.

## Exports

start()  
start(File)  
start(Mode)  
start(Mode, File)

> Types:
> : 
>   Mode = local | global  
>   File = string()

> Starts Debugger.
> 
> If given a file name as argument, Debugger will try to load its settings from this file. Refer to Debugger User's Guide for more information about settings.
> 
> If given *local* as argument, Debugger will interpret code only at the current node. If given *global* as argument, Debugger will interpret code at all known nodes, this is the default.

quick(Module, Name, Args)

> Types:
> : 
>   Module = Name = atom()  
>   Args = [term()]

> This function can be used to debug a single process. The module *Module* is interpreted and *apply(Module,Name,Args)* is called. This will open an Attach Process window, refer to Debugger User's Guide for more information.

## Referenced By

**[int](https://linux.die.net/man/3/int)** (3)