---
title: "wsdl(1): Mono's Web Service Proxy Generator - Linux man pagetemu"
source: "https://linux.die.net/man/1/wsdl"
---

# wsdl(1) - Linux man page

## Name

wsdl - Mono's Web Service Proxy Generator

## Synopsis

**wsdl** [options] [path | url]

## Description

*wsdl* is a tool for generating proxy classes that can be used to access to web services. The tool reads a WSDL document from the provided path or url, and downloads referenced schemas or other WSDL documents if needed.

This tool is used to target the 1.x API, for targetting the 2.x API, please use the wsdl2 tool.

## Options

The following options are available:

*-appsettingurlkey:key* "-urlkey:key"
: Specifies that the url for the services should be read from the <appsettings> section of the configuration file, using the provided key.

*-appsettingbaseurl:url* , "-baseurl:url"
: Specifies a base URL for the service. The final URL will be constructed by combining this value with the URL read from the *-appsettingurlkey* option, and the *-type:typename, assembly* Generate a proxy for a compiled web service class. The URL parameter can be used to providethe location of the service. *location* attribute specified in the WSDL document.

*-language:language* , "-l"
: Language of the code to generate. It can be CS for C# (default), Boo for Boo and VB for Visual.Basic.

Alternatively you can specify a full type name for a CodeProvider, for
: 
  example, you could use this to generate code for the imaginary "MyLan" language which has the following full type:
  
  ```
  wsdl myservice.wsdl -language:MyLan.MyLanCodeProvider, MyLan.CodeDom, Version=1.0.0.0,
  Culture=neutral, PublicKeyToken=xxyy'
  ```

*-namespace:name* , "-n:name"
: The namespace of the generated classes. If none is specified, the default namespace is used.

*-out:filename* , "-o:filename"
: The target file for generated code.

*-protocol:protocol* , "-p:protocol"
: The protocol for which to generate code. It can be Soap (default), HttpGet or HttpPost.

*-sample:METHOD*
: This will display XML request and reply of the sample invocations to that SOAP message. You can use the -protocol: option to render the message in different forms.

*-server*
: Generate a server skeleton instead of a client proxy.

*-nologo*
: Supress the startup logo.

*-u:username* , "-user:username"
: The user name to use when connecting to the server.

*-p:password* , "-password:password"
: The password to use when connecting to the server.

*-d:domain* , "-domain:domain"
: The domain to use when connecting to the server.

## Authors

Lluis Sanchez Gual ([lluis@ximian.com](mailto:lluis@ximian.com))

## License

wsdl is released under the terms of the GNU GPL.

## See Also

***[disco](https://linux.die.net/man/1/disco)** (1)* , ***[soapsuds](https://linux.die.net/man/1/soapsuds)** (1)* , ***[mono](https://linux.die.net/man/1/mono)** (1)* , ***[mcs](https://linux.die.net/man/1/mcs)** (1)* , ***wsdl2** (1)*

## Referenced By

**[sgen](https://linux.die.net/man/1/sgen)** (1), **[xsd](https://linux.die.net/man/1/xsd)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAdzqu2QSqU97tBxp5w-ZcA&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRixAQyMylKVqUrURnLIK_oShA5Fw_oUXJNNTc2SfmC03x2FxwkxHnL3pOyKM3b9J4XJUf1c2QG35D7ZhHFwybLWQ9xjQ)