# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KLP_Music_Bank.webp

Name: fm1-KLP_Music_Bank
Version: 1.2.1
Release: 1%{?dist}
Summary: A band in a box, not a groovebox you program. One button writes a whole song - melody, chords, bass and drums - in one of eight styles, and plays it on its own synth. Built to back you up: hand the lead back to yourself and rap or play over the rest. Four MIDI channels and four dry stems over USB.
License: MPL-2.0
URL: https://github.com/Kaikani/klp-music-bank
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/klpmusicbank-1.2.1.fwsc

%description
A band in a box, not a groovebox you program. One button writes a whole song - melody, chords, bass and drums - in one of eight styles, and plays it on its own synth. Built to back you up: hand the lead back to yourself and rap or play over the rest. Four MIDI channels and four dry stems over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to Wed Dec 30 2026-1