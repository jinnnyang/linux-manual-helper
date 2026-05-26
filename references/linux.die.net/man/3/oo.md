---
title: "oo(3): Operations on objects - Linux man page"
source: "https://linux.die.net/man/3/oo"
---

# oo(3) - Linux man page

## Name

Oo - Operations on objects

## Module

Module Oo

## Documentation

Module **Oo** :  
**sig end**

Operations on objects

*val* copy : **(< .. > as 'a) -> 'a**

**Oo.copy o** returns a copy of object **o** , that is a fresh object with the same methods and instance variables as **o**

*val* id : **< .. > -> int**

Return an integer identifying this object, unique for the current execution of the program.