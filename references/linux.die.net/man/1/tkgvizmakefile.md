---
title: tkgvizmakefile(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/tkgvizmakefile"
---

# tkgvizmakefile(1) - Linux man page

## Name

tkgvizmakefile - create Tk graphs from Makefiles

## Synopsis

```
tkgvizmakefile [-f makefile] [-T output] [-o outputfile]
               [-reversed] [-prefix prefix] [-tkcanvatype type][rule]
```

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGeP_yYjB7L5EjkW-TBDnpA&pixel=true) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTeYBgNjXC22Gjn-w2WdIHpNC3epRtUKOpK5I-X0vIeoL8emo1pLh9ZhA6AfR8gRqz0ILklbb9aUyoi7T7OHZAFuef31Q)

-f *makefile*

: Use another makefile. Default is "Makefile"

-T *output*
: Choose an output type. Every GraphViz-supported output type is possible (see the description for the "-T" option in the dot manpage) and there is additionally the "tkcanvas" type for dumping the graph to a Canvas widget.

-o *outputfile*
: Write the output to the named file. Ignored for the "tkcanvas" type.

-reversed
: Reverse the arrows.

-prefix *prefix*
: Add the given prefix to each rule

rule
: Start graph output from the named Makefile rule. If missing, the "all" or first rule is used.

-tkcanvastype *type*
: Only for "tkcanvas" type: if *type* is set to "tkgraphviz", then use Tk::GraphViz. if it set to "tkcanvas", then use Tk::Canvas as the output widget. The default is "best", which means try "Tk::GraphViz" first, then "Tk::Canvas".

## See Also

**[dot](https://linux.die.net/man/1/dot)** (1), GraphViz, GraphViz::Makefile, Tk, Tk::GraphViz, Tk::Canvas.