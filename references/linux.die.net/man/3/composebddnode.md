---
title: composebddnode(3) - Linux man page
source: "https://linux.die.net/man/3/composebddnode"
---

# composebddnode(3) - Linux man page

## Name

composebddnode - substitutes a variable by a **bdd** in another **bdd** .

## Synopsys

```
#include "bdd101.h"
bddnode ∗composebddnode( BddSystem, BddNode, Variable, BddSubst )
  bddsystem ∗BddSystem;
  bddnode   ∗BddNode;
  bddvar     Variable;
  bddnode   ∗BddSubst;
```

## Parameters

*BddSystem*

The **bdd** system.

*BddNode*

The **bdd** node.

*Variable*

The variable to find.

*BddSubst*

The **bdd** to substitute with.

## Description

**composebddnode** substitutes all the occurency of the variable *Variable* in the **bdd** node *BddNode* by the **bdd** node *BddSubst* , in the **bdd** system *BddSystem* . If a null pointer is given, the default **bdd** system is used.

## Return Value

**composebddnode** returns the resulting **bdd** node.

## Errors

**"variable xxx out of range, error !"**

: The *Variable* parameter must be less or equal to the *BddSystem->NUMBER_VAR* field.

## Example

```
#include "bdd101.h"
   bddsystem  ∗BddSystem;
   bddcircuit ∗BddCircuit;
   bddnode    ∗BddVariable;
   bddnode    ∗BddNode;
   bddnode    ∗BddSubst;
   chain_list ∗Expr;
   bddvar         Variable;
   BddSystem  = createbddsystem( 100, 1000, 100, 50000 );
   BddCircuit = createbddcircuit( "hello_world", 10, 10, BddSystem );
   Expr = createablbinexpr( ABL_AND,
                            createablatom( "i0" ),
                            createablatom( "i1" ) );
   BddNode = addbddcircuitabl( BddCircuit, Expr );
   freeablexpr( Expr );
   Expr = createablbinexpr( ABL_OR,
                            createablatom( "i2" ),
                            createablatom( "i3" ) );
   BddSubst = addbddcircuitabl( BddCircuit, Expr );
   freeablexpr( Expr );
   BddVariable = searchbddcircuitin( (bddcircuit ∗)0, "i0" );
   Variable = getbddvarbyindex( (bddsystem ∗)0, BddVariable->INDEX );
   BddNode = composebddnode( (bddsystem ∗)0, BddNode, Variable, BddSubst );
   Expr = convertbddcircuitabl( BddCircuit, BddNode );
   /* displays (i1 and (i2 or i3)) */
   viewablexpr( Expr, ABL_VIEW_VHDL );
   freeablexpr( Expr );
   destroybddsystem( (bddsystem ∗)0 );
   destroybddcircuit( (bddcircuit ∗)0 );
```

## See Also

**[bdd](https://linux.die.net/man/1/bdd)** (1)