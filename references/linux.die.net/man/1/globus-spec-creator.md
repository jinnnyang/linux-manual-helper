---
title: globus-spec-creator(1) - Linux man page
source: "https://linux.die.net/man/1/globus-spec-creator"
---

# globus-spec-creator(1) - Linux man page

## Name

**globus-spec-creator** - Generate an RPM spec file from a GPT source package description

## Synopsis

**globus-spec-creator** [options] [patches ...]

Options:

**-gptfile** filename
: The package's GPT source package description file (mandatory)

**-setupfile** filename
: The corresponding setup package's GPT source package description file (default: none)

**-release** releasenumber
: The RPM release number (default: 1)

**-directory** directory
: The package's source directory in the toolkit installer

**-toolkitversion** versionnumber
: Globus toolkit version (default: 5.2.3)

**-email** emailaddress
: The packagers e-mail address (default: username@hostname)

**-nodoc**
: Disable the generation of the doc RPM

**-help**
: Show help

Arguments:

Each additional argument will be added as a patch in the generated specfile.

## Example

globus-spec-creator -g globus_common-10.2/pkgdata/pkg_data_src.gpt.in -s globus_common_setup-2.6/pkgdata/pkg_data_src.gpt.in -r 3 -d common/source

## See Also

See [http://fedoraproject.org/wiki/PackagingDrafts/Globus](http://fedoraproject.org/wiki/PackagingDrafts/Globus) for additional information and examples.

## Author

Mattias Ellert <[mattias.ellert@fysast.uu.se](mailto:mattias.ellert@fysast.uu.se)>