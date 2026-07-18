%global tl_name xelatex-dev
%global tl_revision 71363
%global tl_bin_links xelatex-dev:xetex

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	TeX Live package xelatex-dev
Group:		Publishing
URL:		https://www.ctan.org/pkg/xelatex-dev
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xelatex-dev.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(babel)
Requires:	texlive(cm)
Requires:	texlive(hyphen-base)
Requires:	texlive(knuth-lib)
Requires:	texlive(l3backend-dev)
Requires:	texlive(l3kernel-dev)
Requires:	texlive(latex-base-dev)
Requires:	texlive(latex-firstaid-dev)
Requires:	texlive(latex-fonts)
Requires:	texlive(lm)
Requires:	texlive(tex-ini-files)
Requires:	texlive(unicode-data)
Requires:	texlive(xelatex-dev.bin)
Requires:	texlive(xetex)
Provides:	texlive(%{tl_name}) = %{tl_revision}
Provides:	texlive(%{tl_name}.bin) = %{tl_revision}
Provides:	texlive-%{tl_name}.bin = %{EVRD}

%description
TeX Live package xelatex-dev.

