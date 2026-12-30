# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Beach__1981.webp

Name: fm1-Beach__1981
Version: 0.2.1
Release: 1%{?dist}
Summary: Inspired by Beach House and the Yamaha PS-20, Beach, 1981 pairs 13 voices with eight rhythms and two drum kits. Latch a plucked arpeggio, let the bass follow your chords, then bring in the strings with a little pitch drift and stereo chorus.
License: MIT
URL: https://github.com/attractify-logan/beach-1981
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/beach1981-0.2.1.fwsc

%description
Inspired by Beach House and the Yamaha PS-20, Beach, 1981 pairs 13 voices with eight rhythms and two drum kits. Latch a plucked arpeggio, let the bass follow your chords, then bring in the strings with a little pitch drift and stereo chorus.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.1-1
- update to Wed Dec 30 2026-1