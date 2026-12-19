# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-FMTRON.webp

Name: fm1-FMTRON
Version: 1.9.53
Release: 1%{?dist}
Summary: Mellotron-style tape rompler for FM-1: 12 selectable CC0 instruments (78 in editor + your WAVs), 1 of 8 rhythm kits, Sloop groovebox, SAT/WOW/FLUT/WEAR.
License: GPL-3.0
URL: https://github.com/Tower0fSilence/FMtron
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmtron-1.9.53.fwsc

%description
Mellotron-style tape rompler for FM-1: 12 selectable CC0 instruments (78 in editor + your WAVs), 1 of 8 rhythm kits, Sloop groovebox, SAT/WOW/FLUT/WEAR.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9.53-1
- update to Sat Dec 19 2026-1