# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BENCH.webp

Name: fm1-BENCH
Version: 1.0.0
Release: 1%{?dist}
Summary: A 1950s electronic music studio after the WDR studio in Cologne: 33 devices (oscillators, noise, filterbank, ring modulator, echo, reverb, analog computer, sequencers) patched freely on the FM-1. Every knob has an input. MIDI keys and CCs, USB audio, 8 projects of 8 patches.
License: GPL-3.0
URL: https://github.com/qu0ne/BENCH-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bench-1.0.0.fwsc

%description
A 1950s electronic music studio after the WDR studio in Cologne: 33 devices (oscillators, noise, filterbank, ring modulator, echo, reverb, analog computer, sequencers) patched freely on the FM-1. Every knob has an input. MIDI keys and CCs, USB audio, 8 projects of 8 patches.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Thu Dec 31 2026-1