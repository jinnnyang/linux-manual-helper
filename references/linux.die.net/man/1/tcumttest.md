---
title: tcumttest(1) - Linux man page
source: "https://linux.die.net/man/1/tcumttest"
---

# tcumttest(1) - Linux man page

## Name

tcutest - test cases of the on-memory database API

## Description

The command ' **tcumttest** ' is a utility for facility test under multi-thread situation. This command is used in the following format. ' *rnum* ' specifies the number of iterations. ' *bnum* ' specifies the number of buckets.

> **tcumttest combo** [ **-rnd** ] ***tnum ***rnum****** [ ***bnum*** ]
> 
> > Peform storing, retrieving, and removing in turn.
> 
> **tcumttest typical** [ **-nc** ] [ **-rr *num*** ] ***tnum ***rnum****** [ ***bnum*** ]
> 
> > Perform typical operations selected at random.

Options feature the following.

> **-rnd** : select keys at random.  
> **-nc** : omit the comparison test.  
> -rr *num* : specifiy the ratio of reading operation by percentage.

This command returns 0 on success, another on failure.

## See Also

***[tcutest](https://linux.die.net/man/1/tcutest)** (1)* , ***[tcucodec](https://linux.die.net/man/1/tcucodec)** (1)* , ***[tcutil](https://linux.die.net/man/3/tcutil)** (3)* , ***[tokyocabinet](https://linux.die.net/man/3/tokyocabinet)** (3)*