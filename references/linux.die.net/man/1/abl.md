---
title: abl(1) - Linux man page
source: "https://linux.die.net/man/1/abl"
---

# abl(1) - Linux man page

## Name

**abl** - Prefixed representation for boolean functions

## Description

*libablmmm.a* is a library that enables to represent a boolean function in a LISP-like form. An ABL is a prefixed internal representation for a boolean function having standard operators as OR,NOR,NAND,XOR,NOT and AND. An ABL is only made up of doublets. A doublet is composed of two fields wich are accessible by the functionnal *#define CAR* and *CDR* . A doublet is implemented with a MBK *chain_list* . *  
Expression* is the generic term for a boolean function represented by an ABL. An expression can be an atomic expression or an operator expression. The function **f = a** is represented by an atomic expression whereas **f = (or a b)** is represented by an operator expression. An atomic expression is made up of a single doublet having the *NEXT* pointer equal to NULL and *DATA* pointer equal to the identifier pointer. A constant atomic expression is an atomic expression having the string "'0'" or "'1'" as identifier.  
An operator expression is more complicated than an atomic expression. It's a list of items, the first item is the head operator of the expression and the following items are the arguments of the expression. It's possible to go trough the arguments by calling the functionnal *#define CDR* . Then each argument is accessible by the functionnal *#define CAR* . An argument can be recursively an atomic or an operator expression. The arity of an operator expression is the number of arguments of the first level.  
Functions are divided into two groups, the low level functions are written with *#define* and are used to manage the ABL internal form, the high level functions are used to manage the boolean expressions. All functions are defined in the file "prefbib.c" ( *#define* in "logmmm.h").

*Functionnal #define*
**ATOM**

- checks the kind of an expression (atomic or operator expression).

**CAR**

- returns the *DATA* pointer of a doublet.

**CADR**

- returns the *DATA* pointer of the *NEXT* pointer of a doublet.

**CDR**

- returns the *NEXT* pointer of a doublet.

**OPER**

- returns the operator number of an operator expression.

**VALUE_ATOM**

- returns the associated *char ** of an atomic expression.
*Functions and procedures*
**addHExpr**

- adds a new arguments at the head of an operator expression.

**addQExpr**

- adds a new arguments at the queue of an operator expression.

**anyExpr**

- returns the value of a logical OR applied on the results of the application of a function on the arguments of an operator expression.

**changeOperExpr**

- changes the operator of the head of an expression.

**charToOper**

- converts an operator string into an operator number.

**copyExpr**

- copies an expression.

**createAtom**

- creates an atomic expression.

**createBinExpr**

- creates a binary operator expression with an eventual merging of the operator.

**createExpr**

- creates the head of an operator expression.

**deleteNumExpr**

- removes the i-th argument in an operator expression.

**devXor2Expr**

- converts XOR 2 to OR-AND.

**devXorExpr**

- removes XOR in an expression.

**displayExpr**

- displays an expression in a prefixed notation.

**displayInfExpr**

- displays an expression in infixed notation.

**equalExpr**

- checks that two expressions are strictly equal.

**equalVarExpr**

- checks that two expressions are syntactically equal.

**everyExpr**

- returns the value of a logical AND applied on the results of the application of a function on the arguments of an operator expression.

**exprToChar**

- converts an expression into a string.

**charToExpr**

- converts a string into an expression.

**flatArityExpr**

- flattens the operators of an expression.

**flatPolarityExpr**

- translates the inverters of an expression to the level of atomic expressions.

**freeExpr**

- frees an expression.

**identExpr**

- gives an identifier from an operator expression.

**lengthExpr**

- returns the number of arguments in an expression.

**mapCarExpr**

- creates a new expression by applying a function to all arguments of an operator expression.

**mapExpr**

- applies a procedure to all the arguments of an operator expression.

**maxExpr**

- returns the highest argument of an operator expression.

**minExpr**

- returns the lowest argument of an operator expression.

**normExpr**

- normalizes an expression.

**notExpr**

- complements an expression and eventually does a simplification.

**numberAtomExpr**

- returns the number of atoms in an expression.

**numberOccExpr**

- returns the number of time an atom appears in an expression.

**numberOperBinExpr**

- returns the number of equivalent binary operators in an expression.

**operToChar**

- converts an operator number into an operator string.

**profExpr**

- returns the depth of an expression.

**profAOExpr**

- returns the depth of an expression without taking the inverters into account.

**searchExpr**

- searches for a specific atom in an expression.

**searchNumExpr**

- fetches the i-th argument in an operator expression.

**searchOperExpr**

- searches for an operator in an expression.

**simplif10Expr**

- makes simplifications on an expression including constant atomic expressions.

**simplifNotExpr**

- makes simplifications on an expression including inverters.

**sortExpr**

- sorts an expression.

**substExpr**

- copies an expression by substituting a given atom by an expression.

**substPhyExpr**

- substitutes an atomic expression by an expression within an expression.
**supportChain_listExpr**

- returns the support of an expression in a *chain_list* .

**supportPtype_listExpr**

- returns the support of an expression in a *ptype_list* .

**wPMExpr**

- returns 1 if the pattern matching is possible between two expressions.

## See Also

**[log](https://linux.die.net/man/1/log)** (1), **mbk** (1), **addHExpr** (3), **addQExpr** (3), **anyExpr** (3), **changeOperExpr** (3), **charToExpr** (3), **charToOper** (3), **copyExpr** (3), **createAtom** (3), **createBinExpr** (3), **createExpr** (3), **deleteNumExpr** (3), **devXor2Expr** (3), **devXorExpr** (3), **displayExpr** (3), **displayInfExpr** (3), **equalExpr** (3), **equalVarExpr** (3), **everyExpr** (3), **exprToChar** (3), **flatArityExpr** (3), **flatPolarityExpr** (3), **freeExpr** (3), **identExpr** (3), **lengthExpr** (3), **mapCarExpr** (3), **mapExpr** (3), **maxExpr** (3), **minExpr** (3), **notExpr** (3), **normExpr** (3), **numberAtomExpr** (3), **numberOccExpr** (3), **numberOperBinExpr** (3), **operToChar** (3), **profExpr** (3), **profAOExpr** (3), **searchExpr** (3), **searchNumExpr** (3), **searchOperExpr** (3), **simplif10Expr** (3), **simplifNotExpr** (3), **sortExpr** (3), **substExpr** (3), **substPhyExpr** (3), **supportChain_listExpr** (3), **supportPtype_listExpr** (3). **PMExpr** (3).

## Referenced By

**[abltobddcct](https://linux.die.net/man/3/abltobddcct)** (3), **[addablhexpr](https://linux.die.net/man/3/addablhexpr)** (3), **[addablqexpr](https://linux.die.net/man/3/addablqexpr)** (3), **[addbddcircuitabl](https://linux.die.net/man/3/addbddcircuitabl)** (3), **[bddtoablcct](https://linux.die.net/man/3/bddtoablcct)** (3), **[convertbddcircuitabl](https://linux.die.net/man/3/convertbddcircuitabl)** (3), **[convertbddcircuitsumabl](https://linux.die.net/man/3/convertbddcircuitsumabl)** (3), **[convertbddmuxabl](https://linux.die.net/man/3/convertbddmuxabl)** (3), **[convertbddnodeabl](https://linux.die.net/man/3/convertbddnodeabl)** (3), **[convertbddnodesumabl](https://linux.die.net/man/3/convertbddnodesumabl)** (3), **[createablatom](https://linux.die.net/man/3/createablatom)** (3), **[createablbinexpr](https://linux.die.net/man/3/createablbinexpr)** (3), **[createablnotexpr](https://linux.die.net/man/3/createablnotexpr)** (3), **[createabloper](https://linux.die.net/man/3/createabloper)** (3), **[createablunaryexpr](https://linux.die.net/man/3/createablunaryexpr)** (3), **[createablxorbinexpr](https://linux.die.net/man/3/createablxorbinexpr)** (3), **[delablexpr](https://linux.die.net/man/3/delablexpr)** (3), **[delablexprnum](https://linux.die.net/man/3/delablexprnum)** (3), **[devablxorexpr](https://linux.die.net/man/3/devablxorexpr)** (3), **[devdupablxorexpr](https://linux.die.net/man/3/devdupablxorexpr)** (3), **[dupablexpr](https://linux.die.net/man/3/dupablexpr)** (3), **[flatablexpr](https://linux.die.net/man/3/flatablexpr)** (3), **[freeablexpr](https://linux.die.net/man/3/freeablexpr)** (3), **[getablexprdepth](https://linux.die.net/man/3/getablexprdepth)** (3), **[getablexprlength](https://linux.die.net/man/3/getablexprlength)** (3), **[getablexprmax](https://linux.die.net/man/3/getablexprmax)** (3), **[getablexprmin](https://linux.die.net/man/3/getablexprmin)** (3), **[getablexprnum](https://linux.die.net/man/3/getablexprnum)** (3), **[getablexprnumatom](https://linux.die.net/man/3/getablexprnumatom)** (3), **[getablexprnumbinoper](https://linux.die.net/man/3/getablexprnumbinoper)** (3), **[getablexprnumocc](https://linux.die.net/man/3/getablexprnumocc)** (3), **[getablexprsupport](https://linux.die.net/man/3/getablexprsupport)** (3), **[isablbinaryoper](https://linux.die.net/man/3/isablbinaryoper)** (3), **[isablequalexpr](https://linux.die.net/man/3/isablequalexpr)** (3), **[isablnameinexpr](https://linux.die.net/man/3/isablnameinexpr)** (3), **[isabloperinexpr](https://linux.die.net/man/3/isabloperinexpr)** (3), **[isablsimilarexpr](https://linux.die.net/man/3/isablsimilarexpr)** (3), **[isablunaryoper](https://linux.die.net/man/3/isablunaryoper)** (3), **[mapablanyexpr](https://linux.die.net/man/3/mapablanyexpr)** (3), **[mapableveryexpr](https://linux.die.net/man/3/mapableveryexpr)** (3), **[mapablexpr](https://linux.die.net/man/3/mapablexpr)** (3), **[mapabloperexpr](https://linux.die.net/man/3/mapabloperexpr)** (3), **[polarablexpr](https://linux.die.net/man/3/polarablexpr)** (3), **[polardupablexpr](https://linux.die.net/man/3/polardupablexpr)** (3), **[simpablexpr](https://linux.die.net/man/3/simpablexpr)** (3), **[simpdupablexpr](https://linux.die.net/man/3/simpdupablexpr)** (3), **[substablexpr](https://linux.die.net/man/3/substablexpr)** (3), **[substdupablexpr](https://linux.die.net/man/3/substdupablexpr)** (3), **[unflatablexpr](https://linux.die.net/man/3/unflatablexpr)** (3), **[vhdlablname](https://linux.die.net/man/3/vhdlablname)** (3), **[vhdlablvector](https://linux.die.net/man/3/vhdlablvector)** (3), **[viewablexpr](https://linux.die.net/man/3/viewablexpr)** (3), **[viewablexprfile](https://linux.die.net/man/3/viewablexprfile)** (3), **[viewablexprstr](https://linux.die.net/man/3/viewablexprstr)** (3)