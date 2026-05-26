---
title: compile_p6grammar.pl(1) - Linux man page
source: "https://linux.die.net/man/1/compile_p6grammar.pl"
---

# compile_p6grammar.pl(1) - Linux man page

## Name

compile_p6grammar.pl - Compile Perl 6 Grammars to Perl 5 Modules

## Synopsis

```
$ util/compile_p6grammar.pl examples/adder.grammar > Adder.pm
$ perl -MAdder -e 'print Adder->add("3 + 23")->(), "\n"'
$ cat examples/adder.grammar
  grammar Adder;

  token add {
      (\d+) <?ws>? '+' <?ws>? (\d+) { return $/[0] + $/[1] }
  }
$
```

## Options

```
-D      Specify the safe mode in which no action blocks are allowed
        in the grammar spec.
-T      Specify the tracing mode in which the parser generated will
        emit tracing info to stdout.
```

## Description

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVlSWLYZi5IAw5tD8Vh7JvGiR1IvbZpguS6D6axwHJ4SVZQsH2dpFzCPFSAYMYnOUf0erYYeWzEDQ5HgTOME0Ytx3XjcQCxamOC1_s_OlLk-I74ckqBzj3ubPma1sZz7Eu-8BMBnr0GYzXPjVrzsL-CCv4aG3vscQ1X8HgQGIPyDScRhJUaNZmRR4IgrVJy1qLvje_BmWuYGUore5FX6fSmLwANQGnGcvpge26zkkNsFYASV3N8G7nQ08qoaP0QTJMzl_gpcnEww68oURw63KYQ7C8wCzOxh1D5B8JCfOvI0euTxmzlnRU98j-TmLMrAZCm9j5rLYlhoO5ic3srVDjXLkIC7zvbVX2XXLySttMkT1TbZcp6dQaKlOIP1cGCpMY5DPVtdPfKAiUkHDzIkm0ymAfqVBLUggMVl5JwpQrGlnMCOrsT__qcGF7-FlLCh3SBcCkwmWrw9Pi6DUW8Y8XNLNc9hauNqjPXoj-G4xPizB-5MFzEDbx92RP5j7QTI5LI5oR1vZAJq0mHfD7iXPdRec6L1sdutZddTMrakHyX5oI53I7_Urm7HdWQXkOhg1ZOFDL7L8HuYXTlW1JyMkDwu2pLcHZjjhD_Hy9Fbif2XkK7cHraLjGUCNrUFONVfu7YmXYS9NotQB1-VLC6zC42qEZk05mLWwqUGlbPY-ZV8v2zLbRyosK05ZhX0BzpZ1ceHHbR-1uAdzTrYG9bd6A1RZ068RXOQQwl2CtMLCFr39_QY7SVoDyrwzpcN6YhDH6r_Z7_-yRCwuDmTCau4bDTOdiurKHdDzutnwHq_lA3YEEwnalnU8GOrWvV4XdaFQDENVXXzjkaVFpHxbo3CaJQKaT9pSAO_lIzbRcU-52r9nHbP29pTPEHpCohQu8gSr_gH8WxIDC90W9XYk7ihLHingFZvn1NZy75FJdyoh3gAxpipP8QL4_Japqlh6TqmivG0tmtYb_Pyk1BLh8A8PnOSeoQU8rTIvVRMnuNW0WC5mYmLt-MryawhsKA6yfbTnLeSaFXgWmsnao15a1G5yFdTWM8siUgkQPeAlXL1M0hHIditWPZB3ITdF9jaCAQoUkkI-X4RcWugUoej1-a9quba96DVVpvv7PfGeB4PhBGekes0yPHoexLi4L2ZEkSJBM3-PI3UhvwPno_w_avsP2d5vkR7J0hDj4aL0bqNXQsebph1pvDzZjZtCNeBeqbv0hcsMS50BTXkucKcs4jUpxi81zEW7yy0s-kpwRJm4UzC4DVtBjU4sQiDxxD4eUUMpyY68pYcAXLchlYNcCkKR0PktKO1rcxV7mvCK5mvwFABteqTTs2AQ6PjVPV2JrVhYoDCcLmZWIi6MtB4RF1vSEDLtCaTHIDLgfhyp0VIaJmJW1EbgpCYvf1xKmSiiCUTsC48jV8a5QY5bQMe8BnoNfZtCO7Go1Ox1Vfy-34nBg4ogNZbYnmw9terZ8Hojoob9chgv3MtCH26n3pZNz_soljXAZDjJafvCcBTCBosHPZOptuodQM8qVKDUzW5VOqFDpYKcn-Qg101l1gShIbXOUqIxVRqUJ3Z4mrfLRhgFGSNyZx8dZvPd7toohjMxf2krXpjFBLYl4oaXiKPG8Z6qArVvHnJQdI01E9CnckwNXFkmbqNYDapVs491WNFm0j41rxN0RytEAV_n_W2PstHHyzyGKLHoKrjW4nJTPvlAO4Ke4Ztpcp34ZK2QiAkmbencHcuyaW66eJ-z7vPlxITzwtT6Lhj4lQZzAB3XJ_th5MNCr3gXq9dk80lKgkzy9EWAXVDudy8Zvg0-0YCyjOM4k52AkTvWuUb7hbYyYZNnSmYErGKBaQO1sRpJsKGsl4PvIpQXpXxc-SyjDR9pdE4eCcZD79XR6aRkOjnFFuoyNTv6yLpO-BlFbMLD2qCIksShvaby5akq4tEQh0Ado0OysiDMNLtLBtYWh3Y4esDqqUPSDbZQh-CRHDcJqcuLMUziRiaRHxq13d5MSbgnjwMLGc87hTEYqIyLWJckpetL9u5w0-1pw93eF0jDgAIinqJZfylFkAlIh9ujVZUYLOrrq4Me8pkzHeLcdm5IO4KZkSQkL9jBECwCU9CPm5zDbwy0HVAZrkchntGLBSh002eG5yMB8_DYqoXxi4Sen47K3Ivm1nHZmz39-mFImlxFR0m1LOYDQ_QNob-d4dUQdAamPC0VwNQjf1FNfK4Cr65RfRrxb7kzUsinop_ll5uHsT9NW2nYq2wEo81iXd4bVn7DibTlfN55Fr7xrkU9_k5VOdTeryFhhIQsRpiZUDMGuU5KRi-1OPi2jBUoc5TmfgcNjhRh6u_Y3WEs8jlix_GV9b_aXFY7JnTFDYFgCHd44pG-Ik661D3rjIaYMQtL9fOTKpbrOXliJ-tvsU4mvYcvRvW8AIxl9Up3AFWO3vszC-O4WJKm3A1r0sqIzkG7rgJSrOecruR2u5j0Yg1zDcoH9E&opi=122715837)Learn moreReplayLearn more

Used to convert grammars in Perl 6 syntax into Perl 5 modules.

## Authors

The Pugs Team <[perl6-compiler@perl.org](mailto:perl6-compiler@perl.org)>.

## See Also

The Perl 6 Rules Spec: <[http://dev.perl.org/perl6/doc/design/syn/S05.html](http://dev.perl.org/perl6/doc/design/syn/S05.html)>

## Copyright

Copyright 2006, 2007 by Nathan Gray and Agent Zhang (<[agentzh@yahoo.cn](mailto:agentzh@yahoo.cn)>).

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

See <[http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)>

## See Also

"A graphical tracer for Perl 6 regexes based on PCR " <[http://pugs.blogs.com/pugs/2007/10/a-graphical-tra.html](http://pugs.blogs.com/pugs/2007/10/a-graphical-tra.html)>.

Pugs::Compiler::Grammar, Pugs::Compiler::Rule, Pugs::Compiler::Regex, <[http://perlcabal.org/syn/S05.html](http://perlcabal.org/syn/S05.html)>.