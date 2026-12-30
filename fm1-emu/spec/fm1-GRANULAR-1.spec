# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GRANULAR-1.webp

Name: fm1-GRANULAR-1
Version: 1.1
Release: 1%{?dist}
Summary: Polyphonic granular synth inspired by the Evil Pet: 12 grains, 8 voices, FX and delay, launch pads, glitch drum machine (clicks, sine pings, noise ticks) that can feed the grains, generative rhythm, formant voice (IT/EN), Asteroids-style display.
License: GPL-3.0
URL: https://github.com/psharp5/granular-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/granular1-1.1.fwsc

%description
Polyphonic granular synth inspired by the Evil Pet: 12 grains, 8 voices, FX and delay, launch pads, glitch drum machine (clicks, sine pings, noise ticks) that can feed the grains, generative rhythm, formant voice (IT/EN), Asteroids-style display.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Wed Dec 30 2026-1