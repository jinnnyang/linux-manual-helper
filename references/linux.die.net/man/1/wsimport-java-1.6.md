---
title: "wsimport-java-1.6.0-openjdk(1): JAX-WS 2.0 Beta - Linux man page"
source: "https://linux.die.net/man/1/wsimport-java-1.6.0-openjdk"
---

# wsimport-java-1.6.0-openjdk(1) - Linux man page

## Name

wsimport - JAX-WS 2.0 Beta

## Synopsis

```
wsimport [options] <wsdl>
```

## Description

The *wsimport* tool generates JAX-WS portable artifacts, such as:

: 
  o
  
  Service Endpoint Interface (SEI)
  
  o
  
  Service
  
  o
  
  Exception class mapped from wsdl:fault (if any)
  
  o
  
  Async Reponse Bean derived from response wsdl:message (if any)
  
  o
  
  JAXB generated value types (mapped java classes from schema types)

These artifacts can be packaged in a WAR file with the WSDL and schema documents along with the endpoint implementation to be deployed.

wsimport tool can be launched using the command line script wsimport.sh (Unix) or wsimport.bat(windows). There is also and ant task to import and compile the wsdl, see the details below.

## Options

The following table lists the *wsimport* options.

Table 1-1 wsimport Options

Multiple JAX-WS and JAXB binding files can be specified using *-b* option and they can be used to customize various things like package names, bean names, etc. More information on JAX-WS and JAXB binding files can be found in the customization documentation.

**Ant task**

An Ant task for the *wsimport* tool is provided along with the tool. The attributes and elements supported by the Ant task are listed below:

```
<wsimport

     wsdl="..."

     destdir="directory for generated class files"

     sourcedestdir="directory for generated source files"

     keep="true|false"

     extension="true|false"

     verbose="true|false"

     version="true|false"

     wsdlLocation="..."

     catalog="catalog file"

     package="package name"

     <binding dir="..." includes="..." />

 </wsimport>
```
The *binding* attributes is like a *path-like structure* @  
[http://ant.apache.org/manual/using.html#path](http://ant.apache.org/manual/using.html#path) and can also be set via nested *<binding>* elements, respectively. Before this task can be used, a *<taskdef>* element needs to be added to the project as given below:

```
<taskdef name="wsimport" classname="com.sun.tools.ws.ant.WsImport">

     <classpath path="jaxws.classpath"/>

 </taskdef>
```

where *jaxws.classpath* is a reference to a *path-like structure* @  
[http://ant.apache.org/manual/using.html#path](http://ant.apache.org/manual/using.html#path), defined elsewhere in the build environment, and contains the list of classes required by the JAX-WS tools.

## Examples

```
<wsimport

       destdir ="${build.classes.home}"

     debug="true"

     wsdl="AddNumbers.wsdl"

     binding="custom.xml"/>
```

The above example generates client-side artifacts for *AddNumbers.wsdl* , stores *.class* files in the *${build.classes.home}* directory using the *custom.xml* customization file. The classpath used is *xyz.jar* and compiles with debug information on.

```
<wsimport

     keep="true"

     sourcedestdir="${source.dir}"

       destdir ="${build.classes.home}"

     wsdl="AddNumbers.wsdl">

     <binding dir="${basedir}/etc" includes="custom.xml"/>

 </wsimport>
```

The above example generates portable artifacts for *AddNumbers.wsdl* , stores *.java* files in the *${source.dir}* directory, stores *.class* files in the *${build.classes.home}* directory.

## Notes

Summary of Changed and Removed wsimport ant attributes:

**base** replaced by **destdir**

**sourceBase** is replaced by **sourcedestdir**

**wsdlFile** is replaced by **wsdl  
httpProxy** is removed. Use ant's setproxy task instead for proxy configuration. **  
version** is removed

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWvbhjE5BKn2ielS8nDOoz-zKi2KncGjnlXunQdew00Ayt0B1W7uSs-1plIaEnm6pfIprWLJVWyAAXJaznu-d_fQURpDAlDq5tufCpXaLWE28SBYlEkGN3a-DNb1k5P3kLvT3Hh4o1HWRG3iO3TuWgeHK7W8o9a1wxpF6jlakhLVWTNLIuAn6QwOxsfOef8lR2QGP3t4bBCuIJJBeTRTIqZyfpTvf7--bhYzlM89gEnNK1YBMVoi7NG_KVdHULuzC6lHlvnPVXICrHsWGYAq_GZJsKIID415R4mYJVJ_vNCEY7UMaPaRhKr1MSYUeuPbdTN-AXkFPMk6XHR63rJs_-ACJDyJGVpRD3B42-SsuvpVP1h4ejNXTO-yJwz_-_JY81HDfDx0999lotFnmZR01MfzfaaAUUprv34E_iMYSEZHFBn2WRqmNK3jl4A9O3Hv3jf29Jy_j0tiQIDye2h4ouDzKddjfx1ZKkguX4-tPIGzaUC0kJHBNDDP3LyjrlHphN8ISRvtKRMbitAT8NgPV0LlCYfVbH7MFPuDy2-SDkwvXZv9bpG3Yd4G1zRzYFZJltPJClTKK6icXSqRgCFyCVv7Jyq4JVj4CLmJLMs1_ZSANpag05RyTV6aYSlPXfol2syOi9p5-ETCAo1Jqg887XwwIpjJkb3iq-gwSROl-hWH0dvz8IXdko8xnV_OKUr3oeoXk_YQPBXkd4ulcfg32TTFWsIGUo03lPhRO838wueFUs-ZJEIjDoTg-xsaG8qDH44ejD_j54kZgh01f5J48BTJaYdkHJqyjm_2LlG4125PZRb-Cy_NmFLZBLUalpwTsk0HTMPz9gkt8vY2FRSaYRzRXqykCgQJvVaHSyGfgxvYmLGeeCYG11HqSMUdZag2l-X2IKxQxgA0MmRbPtQP3g_IknzqBb-pB4t0f2uuM99U9_XssiY7b8ePsn4cWUdU7ts6DMONwf9IS6_io93IDoM1-VBcsBPEKsocaRUYNiGtkTv2iBdzv0mUO9yLrZ5jwP554uc0PDLzWt4YDeumnEgzYDEtgQ3-O0BeIOIEr8dq4wHccXPRPtcuqoGAngc1LL9tegoQBAkav_K-O-GezuJ5-61iE9HaDhyNn_aBjM5QCim_4tb_ox86T50GvIsy1i8hY26VCW4hoNPAdvSkiXYLnaOCTnEoU3fznvj7dNP3QBvuvgF27ERwVNFS6op6nfmc72wllO-ggA5QgRXCviLbgZktbK_Ok78_6tZ5ggRgke6YZjbQwvjIWvqSNTo0aK2u61GmKxbpaJrj1g9w9VOql6CH5vf2VlRnZTbTneqUVJ5OAoESL5npRAu80eIgeOFhGhaduCrla6qDgkiShSaVRZd7a-EJqilPj5uZW05NaFOTwlFXqVNsoOWZZUb7jqHqY-xoFH6TG3h3Yo4184zQ3fVC98bXLWvTbWZx13aMWFztEmLNSvXcSwG1y4W1bkgFQSZVFQLEsSsjY-IAT7NWr1pLfaG6qni0P19BNn51vM4RpDSX5wRXyibl7Xr3zh6dAN61vGJAN4A-j7E15zYU1P0kyvv7ezcnjXi1gWDwHRQtFqFdi8TgF69WA66pgcGRfhFDoMo1BhA7sK2GhYJnHwEvyexbRAG58wSlPxop2R9orNq1O7v4neho-rGQr7ntTKE01H9fibwGTKz_i9B9pzV3wW6Ff1pE46xScVTW3PUU_34TNHn3Lkmc4Zkj5DDCvDlSIXUjp7dFgHtVo6AJOYLOdO2EKR4xKxCeTcGrj3S4rfyWJvhib500yWywluJ3Wpq0wfsXVJ_k421rf8njmvRrvJbJlwiJqYKZ7RBAsGSPdUWUnErAV34qvQE0bbt_oRcrJjpc2-GEbJ7r04h2DZNX6TR-wmOat-9CYHtFCkzlguD1-90DDETZFyI6BapvkrIiAhHNRev7vnmVsP6FSmubKCiNX60u2SrTFmIQEj9cK8EG_RLr3woVgvFvSsV40RMIt5JU0YKyybBMRJLEL10z549qWpWP_l6w4m66LDR0WkpjNWOYBovYtqCdjzsOAZ95vtWybe9KeIwYOHd3OS4iIetUiMHmC5XnZQc_o9qzz3Naf8av3aqj6bYduNmILpO4MaOGTMOmD5wj2aI2P9xx5PTIa7bRKeXCV84dkP41KEoTHQJTuyrlayD3JrMZhIbMIv2MpZsiGiy2Oq-d6PXB3XBvNSW83B1TW2cXLQfi-9qtYsuZqGLTl-ZtvjT0HuUHhFY1c3HrIYLPhonh2_KXiMJ_XWpbKJPpcuNkE6sl8AbWzMwmUqoBoSs45oW7aVfMI9WkXYvE-KBrb-HumBD4P0vr4Nsk7Xtpmd2A7IWDeV_FPC03YObi4B2gBaFpceJ9Sk529ZPivAFKPymYwEs8IwXK1bMlDMz4ca0I8hycpoQEO0kml8dmOpSMD2MmfAKhVx5ghgJ3TJA_9CfV9U1AxGk2QsR51aFFGWS2wLLvoVwWOlIFGGM2e3O4buIcPP6fnQ2uaMIWwcExfHBXWnfBgTPDFZav-tjpeV26S4NO9chAzaCuNsGtSrKRvfZvjGRq10i9oc7DL3X4clNL9fgEClLuftDLkTX-KCrcr2i51ypnZaHRfLJLmbGCAzE187c3Wq4pDYuwjMt9NQOtix9ZXikR31yLm8FyQtvXKooV1gqLbVnOtfUoBpFn4QH5uT7wFHwBk8T2LsgTpEuaNcGUL2DGyaR0GXifhci6fKLQYQnk3i7RbUhio-5dawyZ0ijo8kBeyRutkuyo6RTP-cTsyIZjEQm0H9GMm-ChzU8sWsPEfR0NjzHAh6Kjb7hM8KI369_AEr4IHb9_BT0sCWCsKMUIlqzWqPYQK2RVNo86KZ0V2Fj3TdgMFX6R_l5-80yGveL1EtbYXfNu45u3RG6UyThidfFn9lzJFs-0DFpy4f0&opi=122715837)Learn moreReplayLearn more