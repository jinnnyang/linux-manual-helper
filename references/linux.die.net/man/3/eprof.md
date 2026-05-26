---
title: "eprof(3): Time Profiling Tool for Erlang - Linux man pagetemu"
source: "https://linux.die.net/man/3/eprof"
---

# eprof(3) - Linux man page

## Name

eprof - A Time Profiling Tool for Erlang

## Description

The module *eprof* provides a set of functions for time profiling of Erlang programs to find out how the execution time is used. The profiling is done using the Erlang trace BIFs. Tracing of local function calls for a specified set of processes is enabled when profiling is begun, and disabled when profiling is stopped.

When using Eprof expect a slowdown in program execution.

## Exports

start() -> {ok,Pid} | {error,Reason}

> Types:
> : 
>   Pid = pid()  
>   Reason = {already_started,Pid}

> Starts the Eprof server which holds the internal state of the collected data.

start_profiling(Rootset) -> profiling | {error, Reason}  
start_profiling(Rootset,Pattern) -> profiling | {error, Reason}

> Types:
> : 
>   Rootset = [atom() | pid()]  
>   Pattern = {Module, Function, Arity}  
>   Module = Function = atom()  
>   Arity = integer()  
>   Reason = term()

> Starts profiling for the processes in *Rootset* (and any new processes spawned from them). Information about activity in any profiled process is stored in the Eprof database.
> 
> *Rootset* is a list of pids and registered names.
> 
> The function returns *profiling* if tracing could be enabled for all processes in *Rootset* , or *error* otherwise.
> 
> A pattern can be selected to narrow the profiling. For instance ca a specific module be selected and only the code processes executes in that module will be profiled.

stop_profiling() -> profiling_stopped | profiling_already_stopped

> Stops profiling started with *start_profiling/1* or *profile/1* .

profile(Fun) -> profiling | {error, Reason}  
profile(Rootset) -> profiling | {error, Reason}  
profile(Rootset,Fun) -> {ok, Value} | {error,Reason}  
profile(Rootset,Fun,Pattern) -> {ok, Value} | {error, Reason}  
profile(Rootset,Module,Function,Args) -> {ok, Value} | {error, Reason}  
profile(Rootset,Module,Function,Args,Pattern) -> {ok, Value} | {error, Reason}

> Types:
> : 
>   Rootset = [atom() | pid()]  
>   Fun = fun() -> term()  
>   Pattern = {Module, Function, Arity}  
>   Module = Function = atom()  
>   Args = [term()]  
>   Arity = integer()  
>   Value = Reason = term()

> This function first spawns a process *P* which evaluates *Fun()* or *apply(Module,Function,Args)* . Then, it starts profiling for *P* and the processes in *Rootset* (and any new processes spawned from them). Information about activity in any profiled process is stored in the Eprof database.
> 
> *Rootset* is a list of pids and registered names.
> 
> If tracing could be enabled for *P* and all processes in *Rootset* , the function returns *{ok,Value}* when *Fun()* / *apply* returns with the value *Value* , or *{error,Reason}* if *Fun()* / *apply* fails with exit reason *Reason* . Otherwise it returns *{error, Reason}* immediately.
> 
> The programmer must ensure that the function given as argument is truly synchronous and that no work continues after the function has returned a value.

analyze() -> ok  
analyze(Type) -> ok  
analyze(Type,Options) -> ok

> Types:
> : 
>   Type = procs | total  
>   Options = [{filter, Filter} | {sort, Sort}  
>   Filter = [{calls, integer()} | {time, float()}]  
>   Sort = time | calls | mfa

> Call this function when profiling has been stopped to display the results per process, that is:
> 
> > *
> > : how much time has been used by each process, and
> > 
> > *
> > : in which function calls this time has been spent.
> 
> Call *analyze* with *total* option when profiling has been stopped to display the results per function call, that is in which function calls the time has been spent.
> 
> Time is shown as percentage of total time and as absolute time.

log(File) -> ok

> Types:
> : 
>   File = atom() | string()

> This function ensures that the results displayed by *analyse/0* and *total_analyse/0* are printed both to the file *File* and the screen.

stop() -> stopped

> Stops the Eprof server.

## Referenced By

**[cprof](https://linux.die.net/man/3/cprof)** (3), **[fprof](https://linux.die.net/man/3/fprof)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDgC1GPWlpslm1c4XQZu6ek&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTGxoJmSE-zHRcBgw30eAXUgReKe-qMT2XpE85FG0kflfOYgxlb6u-tjOy_1oxcKWm3DqTfWuikRLZ8tjwqpENdlPEubw)