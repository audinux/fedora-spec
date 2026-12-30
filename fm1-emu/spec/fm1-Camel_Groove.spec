# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Camel_Groove.webp

Name: fm1-Camel_Groove
Version: 0.2.70
Release: 1.beta%{?dist}
Summary: 0.2.71-beta: two independent decks on one mixer — real TECHNO engine and Greek bouzouki track, neither follows the other, sync tempo/section/levels only; Greek melody different in every track and section, bouzouki middle register, varied intros. Saved patterns keep their sound; CG codes differ…
License: GPL-3.0
URL: https://github.com/JiannisCamel/camel-groove
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/camelgroove-0.2.70-beta.fwsc

%description
0.2.71-beta: two independent decks on one mixer — real TECHNO engine and Greek bouzouki track, neither follows the other, sync tempo/section/levels only; Greek melody different in every track and section, bouzouki middle register, varied intros. Saved patterns keep their sound; CG codes differ…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.70-1.beta
- update to Wed Dec 30 2026-1