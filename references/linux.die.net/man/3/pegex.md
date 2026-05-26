---
title: "pegex(3): Pegex Parser Generator - Linux man pagetemu"
source: "https://linux.die.net/man/3/pegex"
---

# pegex(3) - Linux man page

## Name

Pegex - Pegex Parser Generator

## Synopsis

```
use Pegex;
my $data = pegex($grammar)->parse($input);
```

or more explicitly:

```
use Pegex::Grammar;
use Pegex::AST;
my $grammar = Pegex::Grammar->new(
    grammar => $grammar,
    receiver => Pegex::AST->new(),
);
$grammar->parse($input, 'rule_name');
my $data = $grammar->receiver->data;
```

or customized explicitly:

```
package MyGrammar;
use Pegex::Grammar -base;
has grammar_text => "some grammar text goes here";

package MyReceiver;
use Pegex::Receiver -base;
got_some_rule { ... }
got_other_rule { ... }

package main;
use MyReceiver;
use MyGrammar;
my $receiver = MyReceiver->new();
my $grammar = MyGrammar->new(
    receiver => $receiver,
);
$grammar->parse($input);
my $data = $receiver->data;
```

## Description

Pegex is a Acmeist parser framework. It is a PEG parser grammar syntax, combined with PCRE compatible regular expressions as the match tokens. Pegex draws heavily from Perl 6 rules, but works equivalently in many modern programming languages.

With Pegex you can easily define new mini languages that can be easily compiled in many programming languages.

## A Real World Example

TestML is a new Acmeist unit test language. It is perfect for software that needs to run equivalently in more than one language.

TestML has a language specification grammar: [http://www.testml.org/specification/language/](http://www.testml.org/specification/language/)

The Perl6 implementation of TestML uses this grammar in: [http://github.com/ingydotnet/testml-pm6/blob/master/lib/TestML/Parser/Grammar.pm](http://github.com/ingydotnet/testml-pm6/blob/master/lib/TestML/Parser/Grammar.pm)

All other implementations of TestML use this Pegex grammar: [http://github.com/ingydotnet/testml-pgx/blob/master/testml.pgx](http://github.com/ingydotnet/testml-pgx/blob/master/testml.pgx)

In Perl 5, Pegex::Compiler is used to compile the grammar into this simple data structure (shown in YAML ): [http://github.com/ingydotnet/testml-pgx/blob/master/grammar.yaml](http://github.com/ingydotnet/testml-pgx/blob/master/grammar.yaml)

The grammar can also be precompiled to JSON: [http://github.com/ingydotnet/testml-pgx/blob/master/grammar.json](http://github.com/ingydotnet/testml-pgx/blob/master/grammar.json)

Pegex::Compiler further compiles this into a Perl 5 only graamar tree, which becomes this module: [http://github.com/ingydotnet/testml-pm/blob/master/lib/TestML/Parser/Grammar.pm](http://github.com/ingydotnet/testml-pm/blob/master/lib/TestML/Parser/Grammar.pm)

TestML::Parser::Grammar is a subclass of Pegex::Grammar. It can be used to parse TestML files. TestML::Parser calls the "parse()" method of the grammar with a TestML::Receiver object that receives callbacks when various rules match, and uses the information to build a TestML::Document object. [http://github.com/ingydotnet/testml-pm/blob/master/lib/TestML/Parser.pm](http://github.com/ingydotnet/testml-pm/blob/master/lib/TestML/Parser.pm)

## Repository And Community

The Pegex module can be found on CPAN and on GitHub: <[http://github.com/ingydotnet/pegex-pm](http://github.com/ingydotnet/pegex-pm)>.

Please join the Pegex discussion on #pegex on irc.freenode.net.

## Author

Ingy doet Net <[ingy@cpan.org](mailto:ingy@cpan.org)>

## Copyright

Copyright © 2010. Ingy doet Net.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See [http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBlyn9CmS79aVYAXR0k7UOQ&pixel=true) ![https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-goods-image-g/201365d6a4d/329e35bd-a4e2-4955-865b-c621e9aecad2_5184x5184.jpeg.format.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTkpS-dL1KJ9xf82MW0G2qUn_ZluxVsLLR2fRYqFuPhjJxjW3r5ZP8aO28WhgLJmlYS26zi_dv1kpuRIN65VYvBvL8E7A)