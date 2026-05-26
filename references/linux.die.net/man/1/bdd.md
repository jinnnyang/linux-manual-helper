---
title: bdd(1) - Linux man page
source: "https://linux.die.net/man/1/bdd"
---

# bdd(1) - Linux man page

## Name

bdd - Mutli Reduced Ordered Binary Decision Diagrams

## Description

**bdd** is a library that enables to represent a boolean expression as a Multi Reduced Ordered Binary Decision Diagrams.

**viewbddallocinfo**

- displays memory informations.

**applybddnodenot**

- complements a **bdd** .

**applybddnodeterm**

- applies an operator on two **bdd** nodes.

**applybddnode**

- applies an operator on two **bdd** nodes.

**applybddnodeite**

- computes the IF-THEN-ELSE logical operation.

**applybddnodelist**

- applies an opertor to a **bdd** nodes list.

**addbddassoc**

- creates a new association variables.

**addbddnodeassoc**

- adds a **bdd** node in a variable association.

**delbddassoc**

- deletes a variable association.

**delbddnodeassoc**

- deletes a **bdd** node in a variable association.

**destroybddassoc**

- frees all the variable associations.

**viewbddassoc**

- displays variable associations.

**checkbddvar**

- checks the coherence of a variable.

**checkbddindex**

- checks the coherence of a **bdd** index.

**checkbddoper**

- ckecks the coherence of an operator.

**checkbddassoc**

- checks a variable association.

**checkbddmaxnode**

- checks if the max node reached.

**createbddcircuit**

- creates a **bdd** circuit.

**resetbddcircuit**

- resets a **bdd** circuit.

**destroybddcircuit**

- frees a **bdd** circuit.

**searchbddcircuitin**

- searches a specified input in a circuit.

**addbddcircuitin**

- adds a new input in a circuit.

**addbddcircuitaux**

- adds an auxialiary variable in a circuit.

**searchbddcircuitout**

- searches a specified output in a circuit.

**addbddcircuitout**

- adds a new output in a circuit.

**delbddcircuitout**

- deletes a specified output in a circuit.

**addbddcircuitabl**

- converts an **abl** to a **bdd** node.
**convertbddcircuitabl**

- converts a **bdd** node to an **abl** .

**convertbddcircuitsumabl**

- converts a **bdd** node to an **abl** .

**viewbddcircuit**

- displays a **bdd** circuit.

**cofactorbddnode**

- computes the generalized cofactor.

**restrictbddnode**

- substitutes a variable by zero or one.

**composebddnode**

- substitutes a variable by a **bdd** node.

**convertbddindexabl**

- converts a **bdd** index to an atomic **abl** .

**convertbddmuxabl**

- converts a **bdd** node to a multiplexor.

**convertbddnodeabl**

- converts a **bdd** node to an **abl** .
**convertbddnodesumabl**

- converts a **bdd** node to an **abl** .

**existbddnodeassocon**

- computes an existantial quantification.
**existbddnodeassocoff**

- computes an existantial quantification.

**garbagebddsystem**

- forces a **bdd** garbage collection.

**implybddnode**

- computes a **bdd** that implies a conjonction.

**intersectbddnode**

- tests for an intersection.

**markbddnode**

- marks a **bdd** node.

**unmarkbddnode**

- clears a marked **bdd** node.

**getbddnodenum**

- gets the number of nodes in a **bdd** .

**getbddnodesize**

- gets the number of nodes in a **bdd** .

**addbddnode**

- adds a new **bdd** node.

**addbddnodelist**

- adds a node in a *chain_list* .

**delbddnode**

- deletes a **bdd** node.

**delbddnodelist**

- deletes a list of **bdd** nodes.

**viewbddnode**

- displays a **bdd** node.

**incbddrefext**

- increments the number of external reference.

**incbddrefint**

- increments the number of internal reference.

**decbddrefext**

- decrements the number of external reference.

**decbddrefint**

- decrements the number of internal reference.

**setbddrefext**

- sets a node visible from outside.

**unsetbddrefext**

- sets a node invisible from outside.
**clearbddsystemrefint**

- clears all the internal references.

**clearbddsystemrefext**

- clears all the external references.

**clearbddsystemref**

- clears all the references.

**relprodbddnodeassoc**

- computes a relation
product.
**reorderbddsystemsimple**

- reorders the **bdd** nodes.

**reorderbddsystemwindow**

- reorders the **bdd** nodes.

**reorderbddsystemtop**

- reorders the **bdd** nodes.
**reorderbddsystemdynamic**

- sets the dynamic reorder parameters.

**satisfybddnode**

- finds a satisfying path for a **bdd** .

**simpbddnodedcon**

- simplifies a **bdd** with don't cares on its on-set.

**simpbddnodedcoff**

- simplifies a **bdd** with don't cares on its off-set

**substbddnodeassoc**

- substitutes variables with **bdd** nodes.

**getbddnodesupport**

- gives the support of a **bdd** node.

**isbddvarinsupport**

- checks if a variable appears in a **bdd** node.

**createbddsystem**

- creates a **bdd** system.

**resetbddsystem**

- resets a **bdd** system.

**destroybddsystem**

- frees a **bdd** system.

**viewbddsystem**

- displays a **bdd** system.

**viewbddsysteminfo**

- displays statisticals informations.

**testbddcircuit**

- debbugs a **bdd** circuit.

**addbddvar**

- creates a new variable.

**addbddvarlast**

- creates a new variable.

**addbddvarfirst**

- creates a new variable.

**addbddvarbefore**

- creates a new variable.

**addbddvarafter**

- creates a new variable.

**sweepbddvar**

- sweeps all the unused nodes for a variable.

**swapbddvar**

- swaps two contigous variables.

**getbddvarbyindex**

- converts **bdd** index to a variable number.

**getbddvarindex**

- converts a variable number in a **bdd** index.

**getbddvarnode**

- gives the **bdd** node of a variable.
**getbddvarnodebyindex**

- gives the **bdd** node of a variable.

**addbddvarauxsingle**

- creates an auxiliary variable.

**addbddvarauxglobal**

- creates an auxiliary variable.
libBdd101.a :
**allocbdduserfunc** , **allocbddheath** , **allocbddhnode** , **allocbddhoper** , **allocbddhnodetable** , **allocbddhopertable** , **allocbddblock** , **allocbddnodeblock** , **allocbddvartree** , **allocbddvarchild** , **allocbddvarnode** , **allocbddindexnode** , **allocbddvar** , **allocbddindex** , **allocbddassoc** , **allocbddassocnode** , **allocbddnamein** , **allocbddindexin** , **allocbddsystem** , **allocbddcircuit** , **viewbddallocinfo** , **applybddnodenot** , **applybddnodeterm** , **applybddnode** , **applybddnodeite** , **applybddnodelist** , **addbddassoc** , **addbddnodeassoc** , **delbddassoc** , **delbddnodeassoc** , **destroybddassoc** , **viewbddassoc** , **addbddblock** , **createbddblock** , **resetbddblock** , **destroybddblock** , **viewbddblock** , **checkbddvar** , **checkbddindex** , **checkbddoper** , **checkbddassoc** , **checkbddmaxnode** , **createbddcircuit** , **resetbddcircuit** , **destroybddcircuit** , **searchbddcircuitin** , **addbddcircuitin** , **addbddcircuitaux** , **searchbddcircuitout** , **addbddcircuitout** , **delbddcircuitout** , **addbddcircuitabl** , **convertbddcircuitabl** , **convertbddcircuitsumabl** , **viewbddcircuit** , **cofactorbddnode** , **restrictbddnode** , **composebddnode** , **convertbddindexabl** , **convertbddmuxabl** , **convertbddnodeabl** , **convertbddnodesumabl** , **existbddnodeassocon** , **existbddnodeassocoff** , **freebdduserfunc** , **freebddheath** , **freebddhnode** , **freebddhoper** , **freebddhnodetable** , **freebddhopertable** , **freebddblock** , **freebddnodeblock** , **freebddvartree** , **freebddvarchild** , **freebddvarnode** , **freebddindexnode** , **freebddvar** , **freebddindex** , **freebddassoc** , **freebddassocnode** , **freebddnamein** , **freebddindexin** , **freebddsystem** , **freebddcircuit** , **garbagebddsystem** , **getbddheathvar** , **getbddheath** , **delbddheath** , **setbddhnodefunc** , **getbddhnodesize** , **getbddhnodekey** , **getbddhnodeindex** , **checkbddhnode** , **createbddhnodetable** , **destroybddhnodetable** , **resetbddhnodetable** , **resizebddhnodetable** , **stretchbddhnodetable** , **addbddhnode** , **delbddhnode** , **viewbddhnode** , **viewbddhnodetable** , **viewbddindexnode** , **viewbddvarnode** , **setbddhoperfunc** , **getbddhopersize** , **getbddhoperkey** , **createbddhopertable** , **destroybddhopertable** , **resetbddhopertable** , **addbddhoper** , **searchbddhoper** , **viewbddhoper** , **viewbddhopertable** , **implybddnode** , **intersectbddnode** , **markbddnode** , **unmarkbddnode** , **getbddnodenum** , **getbddnodesize** , **addbddnode** , **addbddnodelist** , **delbddnode** , **delbddnodelist** , **viewbddnode** , **incbddrefext** , **incbddrefint** , **decbddrefext** , **decbddrefint** , **setbddrefext** , **unsetbddrefext** , **clearbddsystemrefint** , **clearbddsystemrefext** , **clearbddsystemref** , **relprodbddnodeassoc** , **reorderbddvartreewindow2** , **reorderbddvartreewindow3** , **reorderbddsystemsimple** , **reorderbddsystemwindow** , **reorderbddsystemtop** , **reorderbddsystemdynamic** , **resizebddvarchild** , **resizebddvarnode** , **resizebddvar** , **resizebddindexnode** , **resizebddindex** , **resizebddassocnode** , **resizebddnamein** , **resizebddindexin** , **satisfybddnode** , **simpbddnodedcon** , **simpbddnodedcoff** , **substbddnodeassoc** , **getbddnodesupport** , **isbddvarinsupport** , **createbddsystem** , **resetbddsystem** , **destroybddsystem** , **viewbddsystem** , **viewbddsysteminfo** , **testbddcircuit** , **addbdduserfunc** , **delbdduserfunc** , **execbdduserfunc** , **destroybdduserfunc** , **newbddvar** , **addbddvar** , **addbddvarlast** , **addbddvarfirst** , **addbddvarbefore** , **addbddvarafter** , **sweepbddvar** , **swapbddvar** , **getbddvarbyindex** , **getbddvarindex** , **getbddvarnode** , **getbddvarnodebyindex** , **addbddvarauxsingle** , **addbddvarauxglobal** , **searchbddvartree** , **deltabddvartree** , **shiftbddvartree** , **addbddvartree** , **swapbddvartree** , **createbddvartree** , **resetbddvartree** , **destroybddvartree** , **viewbddvartree** .

## See Also

****[aut](https://linux.die.net/man/1/aut)** (1),abl** (1).

## Referenced By

**[abltobddcct](https://linux.die.net/man/3/abltobddcct)** (3), **[addbddassoc](https://linux.die.net/man/3/addbddassoc)** (3), **[addbddcircuitabl](https://linux.die.net/man/3/addbddcircuitabl)** (3), **[addbddcircuitin](https://linux.die.net/man/3/addbddcircuitin)** (3), **[addbddcircuitout](https://linux.die.net/man/3/addbddcircuitout)** (3), **[addbddnode](https://linux.die.net/man/3/addbddnode)** (3), **[addbddnodeassoc](https://linux.die.net/man/3/addbddnodeassoc)** (3), **[addbddnodelist](https://linux.die.net/man/3/addbddnodelist)** (3), **[addbddvar](https://linux.die.net/man/3/addbddvar)** (3), **[addbddvarafter](https://linux.die.net/man/3/addbddvarafter)** (3), **[addbddvarbefore](https://linux.die.net/man/3/addbddvarbefore)** (3), **[addbddvarfirst](https://linux.die.net/man/3/addbddvarfirst)** (3), **[addbddvarlast](https://linux.die.net/man/3/addbddvarlast)** (3), **[addlistbdd](https://linux.die.net/man/3/addlistbdd)** (3), **[applybdd](https://linux.die.net/man/3/applybdd)** (3), **[applybddnode](https://linux.die.net/man/3/applybddnode)** (3), **[applybddnodeite](https://linux.die.net/man/3/applybddnodeite)** (3), **[applybddnodelist](https://linux.die.net/man/3/applybddnodelist)** (3), **[applybddnodenot](https://linux.die.net/man/3/applybddnodenot)** (3), **[applybddnodeterm](https://linux.die.net/man/3/applybddnodeterm)** (3), **[applybinbdd](https://linux.die.net/man/3/applybinbdd)** (3), **[bddtoablcct](https://linux.die.net/man/3/bddtoablcct)** (3), **[clearbddsystemref](https://linux.die.net/man/3/clearbddsystemref)** (3), **[clearbddsystemrefext](https://linux.die.net/man/3/clearbddsystemrefext)** (3), **[clearbddsystemrefint](https://linux.die.net/man/3/clearbddsystemrefint)** (3), **[cofactorbddnode](https://linux.die.net/man/3/cofactorbddnode)** (3), **[composebdd](https://linux.die.net/man/3/composebdd)** (3), **[composebddnode](https://linux.die.net/man/3/composebddnode)** (3), **[constraintbdd](https://linux.die.net/man/3/constraintbdd)** (3), **[convertbddcircuitabl](https://linux.die.net/man/3/convertbddcircuitabl)** (3), **[convertbddcircuitsumabl](https://linux.die.net/man/3/convertbddcircuitsumabl)** (3), **[convertbddindexabl](https://linux.die.net/man/3/convertbddindexabl)** (3), **[convertbddmuxabl](https://linux.die.net/man/3/convertbddmuxabl)** (3), **[convertbddnodeabl](https://linux.die.net/man/3/convertbddnodeabl)** (3), **[convertbddnodesumabl](https://linux.die.net/man/3/convertbddnodesumabl)** (3), **[createbddcircuit](https://linux.die.net/man/3/createbddcircuit)** (3), **[createbddsystem](https://linux.die.net/man/3/createbddsystem)** (3), **[createnodetermbdd](https://linux.die.net/man/3/createnodetermbdd)** (3), **[decbddrefext](https://linux.die.net/man/3/decbddrefext)** (3), **[decbddrefint](https://linux.die.net/man/3/decbddrefint)** (3), **[delbddassoc](https://linux.die.net/man/3/delbddassoc)** (3), **[delbddcircuitout](https://linux.die.net/man/3/delbddcircuitout)** (3), **[delbddnode](https://linux.die.net/man/3/delbddnode)** (3), **[delbddnodeassoc](https://linux.die.net/man/3/delbddnodeassoc)** (3), **[delbddnodelist](https://linux.die.net/man/3/delbddnodelist)** (3), **[destroybdd](https://linux.die.net/man/3/destroybdd)** (3), **[destroybddassoc](https://linux.die.net/man/3/destroybddassoc)** (3), **[destroybddcircuit](https://linux.die.net/man/3/destroybddcircuit)** (3), **[destroybddsystem](https://linux.die.net/man/3/destroybddsystem)** (3), **[displaybdd](https://linux.die.net/man/3/displaybdd)** (3), **[existbddnodeassocoff](https://linux.die.net/man/3/existbddnodeassocoff)** (3), **[existbddnodeassocon](https://linux.die.net/man/3/existbddnodeassocon)** (3), **[garbagebddsystem](https://linux.die.net/man/3/garbagebddsystem)** (3), **[gcnodebdd](https://linux.die.net/man/3/gcnodebdd)** (3), **[getbddnodenum](https://linux.die.net/man/3/getbddnodenum)** (3), **[getbddnodesize](https://linux.die.net/man/3/getbddnodesize)** (3), **[getbddnodesupport](https://linux.die.net/man/3/getbddnodesupport)** (3), **[getbddvarbyindex](https://linux.die.net/man/3/getbddvarbyindex)** (3), **[getbddvarindex](https://linux.die.net/man/3/getbddvarindex)** (3), **[getbddvarnode](https://linux.die.net/man/3/getbddvarnode)** (3), **[getbddvarnodebyindex](https://linux.die.net/man/3/getbddvarnodebyindex)** (3), **[implybddnode](https://linux.die.net/man/3/implybddnode)** (3), **[incbddrefext](https://linux.die.net/man/3/incbddrefext)** (3), **[incbddrefint](https://linux.die.net/man/3/incbddrefint)** (3), **[initializebdd](https://linux.die.net/man/3/initializebdd)** (3), **[intersectbddnode](https://linux.die.net/man/3/intersectbddnode)** (3), **[isbddvarinsupport](https://linux.die.net/man/3/isbddvarinsupport)** (3), **[markallbdd](https://linux.die.net/man/3/markallbdd)** (3), **[markbdd](https://linux.die.net/man/3/markbdd)** (3), **[markbddnode](https://linux.die.net/man/3/markbddnode)** (3), **[notbdd](https://linux.die.net/man/3/notbdd)** (3), **[numbernodeallbdd](https://linux.die.net/man/3/numbernodeallbdd)** (3), **[numbernodebdd](https://linux.die.net/man/3/numbernodebdd)** (3), **[relprodbddnodeassoc](https://linux.die.net/man/3/relprodbddnodeassoc)** (3), **[reorderbddsystemdynamic](https://linux.die.net/man/3/reorderbddsystemdynamic)** (3), **[reorderbddsystemsimple](https://linux.die.net/man/3/reorderbddsystemsimple)** (3), **[reorderbddsystemtop](https://linux.die.net/man/3/reorderbddsystemtop)** (3), **[reorderbddsystemwindow](https://linux.die.net/man/3/reorderbddsystemwindow)** (3), **[resetbdd](https://linux.die.net/man/3/resetbdd)** (3), **[resetbddcircuit](https://linux.die.net/man/3/resetbddcircuit)** (3), **[resetbddsystem](https://linux.die.net/man/3/resetbddsystem)** (3), **[restrictbddnode](https://linux.die.net/man/3/restrictbddnode)** (3), **[satisfybddnode](https://linux.die.net/man/3/satisfybddnode)** (3), **[searchbddcircuitin](https://linux.die.net/man/3/searchbddcircuitin)** (3), **[searchbddcircuitout](https://linux.die.net/man/3/searchbddcircuitout)** (3), **[setbddrefext](https://linux.die.net/man/3/setbddrefext)** (3), **[simpbddnodedcoff](https://linux.die.net/man/3/simpbddnodedcoff)** (3), **[simpbddnodedcon](https://linux.die.net/man/3/simpbddnodedcon)** (3), **[simplifdconebdd](https://linux.die.net/man/3/simplifdconebdd)** (3), **[simplifdczerobdd](https://linux.die.net/man/3/simplifdczerobdd)** (3), **[substbddnodeassoc](https://linux.die.net/man/3/substbddnodeassoc)** (3), **[supportchain_listbdd](https://linux.die.net/man/3/supportchain_listbdd)** (3), **[swapbddvar](https://linux.die.net/man/3/swapbddvar)** (3), **[testbddcircuit](https://linux.die.net/man/3/testbddcircuit)** (3), **[unmarkbddnode](https://linux.die.net/man/3/unmarkbddnode)** (3), **[unsetbddrefext](https://linux.die.net/man/3/unsetbddrefext)** (3), **[upvarbdd](https://linux.die.net/man/3/upvarbdd)** (3), **[viewbddcircuit](https://linux.die.net/man/3/viewbddcircuit)** (3), **[viewbddnode](https://linux.die.net/man/3/viewbddnode)** (3), **[viewbddsystem](https://linux.die.net/man/3/viewbddsystem)** (3), **[viewbddsysteminfo](https://linux.die.net/man/3/viewbddsysteminfo)** (3)