# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Khoomei.webp

Name: fm1-Khoomei
Version: 1.2
Release: 1%{?dist}
Summary: Tuvan throat singing: a drone with a sharp whistle that picks out single harmonics. Khoomei, sygyt and kargyraa styles; keys above the drone play its overtones. Hold and latch modes, MonkSynth-style vowels, sub-octave, gravel, vibrato, vowel drift and reverb.
License: GPL-3.0
URL: https://github.com/chughes87/khoomei-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/khoomei-1.2.fwsc

%description
Tuvan throat singing: a drone with a sharp whistle that picks out single harmonics. Khoomei, sygyt and kargyraa styles; keys above the drone play its overtones. Hold and latch modes, MonkSynth-style vowels, sub-octave, gravel, vibrato, vowel drift and reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1