# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SOLOGAN.webp

Name: fm1-SOLOGAN
Version: 1.0.2
Release: 1%{?dist}
Summary: Two 1970s string machines in one FM-1. Layer six Solina registers or play the split Logan keyboard with independent bass and percussion. Hold chords, add phaser and plate reverb, and save your own sounds.
License: GPL-3.0
URL: https://github.com/eduskii/sologan
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sologan-1.0.2.fwsc

%description
Two 1970s string machines in one FM-1. Layer six Solina registers or play the split Logan keyboard with independent bass and percussion. Hold chords, add phaser and plate reverb, and save your own sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Thu Dec 31 2026-1