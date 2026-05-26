---
title: costransactions_terminator(3) - Linux man page
source: "https://linux.die.net/man/3/costransactions_terminator"
---

# costransactions_terminator(3) - Linux man page

## Name

CosTransactions_Terminator - This module implements the OMG CosTransactions::Terminator interface.

## Description

To get access to the record definitions for the structures use:  
*-include_lib("cosTransactions/include/CosTransactions.hrl").*

## Exports

commit(Terminator, ReportHeuristics) -> Return

> Types:
> : 
>   Terminator = #objref  
>   ReportHeuristics = boolean()  
>   Return = ok | {'EXCEPTION', E}  
>   E = #'CosTransactions_HeuristicMixed'{} | #'CosTransactions_HeuristicHazrd'{} | #'CosTransactions_TransactionRolledBack'{}

> This operation initiates the two-phase commit protocol. If the transaction has not been marked *'rollback only'* and all the participants agree to commit, the operation terminates normally. Otherwise, the TransactionRolledBack is raised. If the parameter *ReportHeuristics* is true and inconsistent outcomes by raising an Heuristic Exception.

rollback(Terminator) -> Return

> Types:
> : 
>   Terminator = #objref  
>   Return = ok

> This operation roles back the transaction.