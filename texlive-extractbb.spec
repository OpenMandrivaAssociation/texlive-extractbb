%global tl_name extractbb
%global tl_revision 77855

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1.0
Release:	%{tl_revision}.1
Summary:	A reimplementation of extractbb, written in Lua
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/support/extractbb
License:	other-free cc-by-sa-4
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/extractbb.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/extractbb.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(extractbb.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
extractbb is a program that exports the dimensions of an image or PDF
file to a plain text format that is easily parsed by TeX. This tool is
rarely run directly by users, but is frequently used by packages running
on XeTeX or upTeX. This package specifically contains a Lua-based
reimplementation extractbb that behaves identically to the original
C-based version distributed with dvipdfmx.

