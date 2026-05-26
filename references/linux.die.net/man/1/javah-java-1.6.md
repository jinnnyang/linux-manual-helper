---
title: javah-java-1.6.0-openjdk(1) - Linux man page
source: "https://linux.die.net/man/1/javah-java-1.6.0-openjdk"
---

# javah-java-1.6.0-openjdk(1) - Linux man page

## Name

javah - C Header and Stub File Generator

**javah** produces C header files and C source files from a Java class. These files provide the connective glue that allow your Java and C code to interact.

## Synopsis

```
javah [ options ] fully-qualified-classname. . .
javah_g [ options ] fully-qualified-classname. . .
```

## Description

**javah** generates C header and source files that are needed to implement native methods. The generated header and source files are used by C programs to reference an object's instance variables from native source code. The .h file contains a struct definition whose layout parallels the layout of the corresponding class. The fields in the struct correspond to instance variables in the class.

The name of the header file and the structure declared within it are derived from the name of the class. If the class passed to **javah** is inside a package, the package name is prepended to both the header file name and the structure name. Underscores (_) are used as name delimiters.

By default **javah** creates a header file for each class listed on the command line and puts the files in the current directory. Use the *-stubs* option to create source files. Use the *-o* option to concatenate the results for all listed classes into a single file.

The new native method interface, Java Native Interface (JNI), does not require header information or stub files. **javah** can still be used to generate native method function proptotypes needed for JNI-style native methods. **javah** produces JNI-style output by default, and places the result in the .h file.

**javah_g** is a non-optimized version of **javah** suitable for use with debuggers like **jdb** .

## Options

-o outputfile

: Concatenates the resulting header or source files for all the classes listed on the command line into *outputfile* . Only one of **-o** or **-d** may be used.

-d directory
: Sets the directory where **javah** saves the header files or the stub files. Only one of **-d** or **-o** may be used.

-stubs
: Causes **javah** to generate C declarations from the Java object file.

-verbose
: Indicates verbose output and causes **javah** to print a message to stdout concerning the status of the generated files.

-help
: Print help message for **javah** usage.

-version
: Print out **javah** version information.

-jni
: Causes **javah** to create an output file containing JNI-style native method function prototypes. This is the default output, so use of **-jni** is optional.

-classpath path
: 
  Specifies the path **javah** uses to look up classes. Overrides the default or the CLASSPATH environment variable if it is set. Directories are separated by colons. Thus the general format for *path* is:
  
  ```
  .:<your_path>
  ```
  
  For example:
  
  ```
  .:/home/avh/classes:/usr/local/java/classes
  ```

As a special convenience, a class path element containing a basename of *** is considered equivalent to specifying a list of all the files in the directory with the extension *.jar* or *.JAR* (a java program cannot tell the difference between the two invocations).  
For example, if directory *foo* contains *a.jar* and *b.JAR* , then the class path element *foo/** is expanded to a *A.jar:b.JAR* , except that the order of jar files is unspecified. All jar files in the specified directory, even hidden ones, are included in the list. A classpath entry consisting simply of *** expands to a list of all the jar files in the current directory. The *CLASSPATH* environment variable, where defined, will be similarly expanded. Any classpath wildcard expansion occurs before the Java virtual machine is started -- no Java program will ever see unexpanded wildcards except by querying the environment. For example; by invoking *System.getenv("CLASSPATH")* .
-bootclasspath path
: Specifies path from which to load bootstrap classes. By default, the bootstrap classes are the classes implementing the core Java 2 platform located in *jre/lib/rt.jar* and several other jar files.

-old
: Specifies that old JDK1.0-style header files should be generated.

-force
: Specifies that output files should always be written.

-Joption
: Pass *option* to the Java virtual machine, where *option* is one of the options described on the reference page for the java application launcher. For example, **-J-Xms48m** sets the startup memory to 48 megabytes.

## Environment Variables

CLASSPATH

: Used to provide the system a path to user-defined classes. Directories are separated by colons, for example,

## See Also

javac, java, jdb, javap, javadoc

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXjY6HbXP48SovY-JFTdtZo-rdBfQbYIL5S8BVYY3sQ8muS6dzZYMmK0vqgbTk9v5HB53VPRRZS2JxwtTDfRUezfc_H-xc1yLlIskgqPQ66G9XEkzboBjwz6YYqXY-DAt8CBOyyy9e_UKgfGL1F_an2kK-ucfx9HPdIyev6wV9KKEcuAXiDzWsaJJapP6nrd0XIs1YX_4qZ1eTldOy6M5pNqi9yDtNoyLp-fYENRNwZ12U6DgCuzEHlyLP4imdvUzNPDtqzhlM2toCJUjV8WvXj0NQj9BNCLXmceJWW1nJHc5Mk-rzOil03yA_5RVr2YVebV6n8hwDlziu_T2L4k26BXwaRJrkktuYjWi3_iVKALGYPF1LGSWzYXd-JzD2URVFv_IvWFWF5BcrSIN91eydK7yr3YpT73cT-2JUWBo4MyrHqvg9JTZ7AqT-qW2LrghG3zTyRFDusywKlR3s8CFugxoN-kB3XaiG1NqOlSlfz6KOW7uJIy6rzMumqBOXJ0lkBORW8Y2RwYpyC9cymAORVS09b6V71UXSZKkGLD8-0CroVcIBzYL-LkHR1-15lvc_y00nyVuN4SGUL9H55TgaEz-q-Yc5ZT5qT9JySwhnGPIWJjVKu4NlHFZP-gTUWhJ7nhltlxw_eV2aCzvkxbaTSAfwmyq9IqmMB-ezDJbTWUohRgl8aB4qdFERJ-XbSwMgaCusne2dulkoOmwMYGjqh4R9QgemtAzFcpE6TrqU88MtPjv99Kg87kxYD6cRg16b5zV3m1F-O4Lx5KklsoJcvu4V1ZAkkRNpvyB9sxl_4DhCZeiBoJxe7-S-DEQgYXJEEfIleOsebf8ow6Vzlo2Fq0RatmVgJG1Vt-7km29eoAecDCLr34cRfRm6SLsIkLskj0G5u8ZBwFwJAWPsEvP6lKoKuDcl9ngWw0l7oEL_o17F-cvPKA29qi_f91cjolrh74LKJxAQBKyQtXqhSMT_P8k8uOdFsjfSkBIBHCjq20Ma-5WrXoy3ncMRXdwk0h8aePqbf28E6_QUhz4hKF5svLjbEEXBNlf-hFjyp_xlcvQqpwvUMAg_GRM30I_GmQ1VLxSYPdxMIKmNIVoMpD2VX2ejMIXeTi5cG8C9JiDGeLMmAWRrLSP90TbWBIN9aAY8y3bg1LRNTVh4RRnvLrhZ62jwlht8D5RUyexYdNIGP89_P3nUY1PNmfGbb-xbSat8BSENWebFSwpm5X3unqE9SSVz3IktbBhJmNNMKzs-KOByNfdScOsA4OPhwFHawRdPT2Ov9l8w2MkWYvPRMVvEPvNrQ_bgeLu0BN9B8C7XCw4XGDasLmrkOWd0bgn5oloTIS0LuZchMCYCjwJD-nr4ZWcht0KqGX_T-z0lD7UWUEktIi4BVeaFSNyctzCj9WPlqc1SnTlRKUNCZP-454ESSEhaH_nnddbfErIPl3dZWk1rO1pdOSttvq8zFYEbKhXCj-iEGekAC5F0Gh-xnRXZEjaxDKgZr1qZ7WNmGg8A_zsJnaHWvavVpi5HyPfxBctce6GyXUeOl7hmw4HQTIs2051weCnxcEV3LI-Ieve1YG7gb028S3spFfoASvEKg3AQBlzqkUIFM3FnSOK2Ns8qZib1di9rAuv_aFlOpJDDPKyNTyUHEMvyx1OdkUyCS8nAOfBqwqk-uJssJMYK9616BDywHNqnGzwFbTkdDzoqZsZxvYc0uZkMUD9CMwJ923eWQ9j37xuuWhftw6CCrKJLLkSRx2iyxRw9-rwl0trsbK_PmcWQyJFs60NKuG4ldubh4Z9y-RDntwMXvmozbNPoQB9fsZXvKCJWXvP7XDo1MJjkiR45dG0tlZ9XBN2cUE0_6Ai_VoUJvf7idOgkpdnlpTWqcdNxh6CssLjRnnX7KW0pl1ZJ2qOxoC8P0nBTG-5XI7QMiSKoxO9gqNFgd4cWmCXzrsFk_8DYOeQM8RGYmbgnTkFp5sxgd8qkQ2vDdEeqdV8YxnwYOrjanOsGGkxM3wTSMwR_vPqZePRGTQY0KQkMn4SBs0-aYjTh7n-ESEnhlIwtdCLm3aJemvUmTlUUAv9ZlmM-ttOGKmbfJvk4UYWoJ0VkfHBZ5yTIDlx7uD9yHt5Z2LgaiC7tEu7KmtqZivTJtU_gUUdhppKvdSujrecc2jdkbubPRtvrQrI_Vy09G44iy5b1UL2bN5QQ-pDPmCZk_zChcdLGHYbsgxPNWiZhlz0bQdSaOgNsEjgZmPB0h2IoA1hCVjo72HWC9_U-8zC1g3Mzq3A6wJL4ExQzH8t3PUqr_EGcnlojvjiQKrI8ofUkRfTThdTZ2GQTw_-q1mzbcdDHtnmDPPcQM7eFUp809ui6L86J7kXFtgiJIhwSda57LWLGlgPwmzxdm_a4IHjWEAHLOuu6Q_S1vT6puczJ7W3vA7FvWshymEWAGiCFws0SBS_Yf2Sz49gJQlC6kca9lCZkFfNR1B52tPwOdf9nOY32Mum07F7qavQ8hOZ63MUqmMsokdKCNWvDc5r856mEvPzyEQOXjCbS1GZrajw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQxiDepiQmpdPVh7pALFgwiTeKkG7_NLsGlfOlHmAL2pyc9NUTDsgGqoQZQe7k3zt4OgQztUYEuLlfm78_vR-MucviKg)