---
title: "tkill(1): Terminate LAM on one node - Linux man pagetemu"
source: "https://linux.die.net/man/1/tkill"
---

# tkill(1) - Linux man page

## Name

tkill - Terminate LAM on one node.

## Syntax

tkill [-dhvN] [-f <killfile>]

## Options

**-d**
: Turn on debugging mode. This implies -v.

**-h**
: Print the command help menu.

**-v**
: Be verbose.

**-N**
: Pretend; do not take action.

**-f <killfile>**
: Use <killfile> as the name of the kill file.

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGeP_yYjB7L5EjkW-TBDnpA&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/da049251-07a0-4d23-b007-0b5be35f75dd.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/algo_check/auto/99def3b6457b842f3e98773b733849cb_1748555345323.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZ3ModPdFnBkak1RBQgcvzwmAScMIpDSJNuVlH08ctlu34AA3H7UF-Qhtj_vykyiKY1yJqvGoM9elNogJKbH-Q4-6PQQ) The *tkill* tool terminates the LAM session started by ***[hboot](https://linux.die.net/man/1/hboot)** (1)* on the local node. *tkill* makes use of a kill file created by the LAM kernel, which contains the process identifiers of every LAM process in ASCII format. A SIGHUP (see ***[signal](https://linux.die.net/man/3/signal)** (3)* ) signal is sent to every process listed in the kill file. *tkill* waits a short period of time for each process to die. By adding the debug option, the user can see the final disposition of each process. The mission is accomplished if all processes end up dead.

In LAM, the first process to be killed is always the kernel. When the kernel receives its termination signal, it propagates the signal to all of its constituent processes. Therefore, *tkill* will ordinarily be racing the kernel to kill all other processes. This redundant aspect of *tkill* allows it to be used as a general purpose tool in association with ***[hboot](https://linux.die.net/man/1/hboot)** (1)* .

## Files

/tmp/lam-$USER@<hostname>
: the kill file, created by the kernel, where $USER is the userid, and <hostname> is the name of the local machine

## See Also

***[hboot](https://linux.die.net/man/1/hboot)** (1)* , ***[lam-helpfile](https://linux.die.net/man/5/lam-helpfile)** (5)*

## Referenced By

**[lamcheckpoint](https://linux.die.net/man/1/lamcheckpoint)** (1), **[lamgrow](https://linux.die.net/man/1/lamgrow)** (1), **[lamhalt](https://linux.die.net/man/1/lamhalt)** (1), **[lamrestart](https://linux.die.net/man/1/lamrestart)** (1), **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1), **[recon](https://linux.die.net/man/1/recon)** (1)