---
title: "lazy(3): Deferred computations - Linux man pagetemu"
source: "https://linux.die.net/man/3/lazy"
---

# lazy(3) - Linux man page

## Name

Lazy - Deferred computations.

## Module

Module Lazy

## Documentation

Module **Lazy** :  
**sig end**

Deferred computations.

*type* **'a** *t* = **'a lazy_t**

A value of type **'a Lazy.t** is a deferred computation, called a suspension, that has a result of type **'a** . The special expression syntax **lazy (expr)** makes a suspension of the computation of **expr** , without computing **expr** itself yet. "Forcing" the suspension will then compute **expr** and return its result.

Note: **lazy_t** is the built-in type constructor used by the compiler for the **lazy** keyword. You should not use it directly. Always use **Lazy.t** instead.

Note: if the program is compiled with the **-rectypes** option, ill-founded recursive definitions of the form **let rec x = lazy x** or **let rec x = lazy(lazy(...(lazy x)))** are accepted by the type-checker and lead, when forced, to ill-formed values that trigger infinite loops in the garbage collector and other parts of the run-time system. Without the **-rectypes** option, such ill-founded recursive definitions are rejected by the type-checker.

*exception* Undefined

*val* force : **'a t -> 'a**

**=== force x forces the suspension x and returns its result. If x has already been forced, Lazy.force x returns the same value again without recomputing it. If it raised an exception, the same exception is raised again. Raise Undefined if the forcing of x tries to force x itself recursively. ===**

*val* force_val : **'a t -> 'a**

**force_val x** forces the suspension **x** and returns its result. If **x** has already been forced, **force_val x** returns the same value again without recomputing it. Raise **Undefined** if the forcing of **x** tries to force **x** itself recursively. If the computation of **x** raises an exception, it is unspecified whether **force_val x** raises the same exception or **Undefined** .

*val* lazy_from_fun : **(unit -> 'a) -> 'a t**

**lazy_from_fun f** is the same as **lazy (f ())** but slightly more efficient.

*val* lazy_from_val : **'a -> 'a t**

**lazy_from_val v** returns an already-forced suspension of **v** This is for special purposes only and should not be confused with **lazy (v)** .

*val* lazy_is_val : **'a t -> bool**

**lazy_is_val x** returns **true** if **x** has already been forced and did not raise an exception.

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMs2PQfBaQHncKwOgasiBLg&pixel=true) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/20150c20000/210c032e-44d8-4a52-a316-4f8aa788e4a5_1000x1000.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRFVjM0K0T2ml9AtWthH1G7dNUY39SFvnhxBewz2tV4-XYSJ7Y3Urrm18-bSmrS80foemMUFL6ibQMciBP4nSh13lVVDg)