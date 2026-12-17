# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-BB-BOB.webp

Name: fm1-BB-BOB
Version: 51
Release: 1%{?dist}
Summary: A 50-tune Western swing bandstand with generated originals, band cues, steel solos and a Then / Now control that brings in acid bass and drum-machine beats.
License: GPL-3.0
URL: https://github.com/TexasRADIO/bb-bob-firmware
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bbbob-51.fwsc

%description
A 50-tune Western swing bandstand with generated originals, band cues, steel solos and a Then / Now control that brings in acid bass and drum-machine beats.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 51-1
- update to Thu Dec 17 2026-1