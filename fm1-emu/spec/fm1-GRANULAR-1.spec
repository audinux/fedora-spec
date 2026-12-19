# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-GRANULAR-1.webp

Name: fm1-GRANULAR-1
Version: 1.0
Release: 1%{?dist}
Summary: Polyphonic granular synth inspired by the Evil Pet: 12 grains, 8 voices, FX and delay with launch pads, 6-voice drum machine with 8 kits, generative rhythm, formant voice (IT/EN) that can feed the grains, Asteroids-style display.
License: GPL-3.0
URL: https://github.com/psharp5/granular-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/granular1-1.0.fwsc

%description
Polyphonic granular synth inspired by the Evil Pet: 12 grains, 8 voices, FX and delay with launch pads, 6-voice drum machine with 8 kits, generative rhythm, formant voice (IT/EN) that can feed the grains, Asteroids-style display.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Sat Dec 19 2026-1