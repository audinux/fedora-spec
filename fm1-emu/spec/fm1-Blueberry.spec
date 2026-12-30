# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Blueberry.webp

Name: fm1-Blueberry
Version: 0.1.12
Release: 1%{?dist}
Summary: Blueberry is an eight-track groovebox for the M-VAVE FM-1. It features a wavetable synth, 59 sample-based drum kits and up to 20 voices of polyphony. The sequencer supports 11 sections of up to 16 bars each. Other features include parameter recording, Control All and pressure-sensitive Punch In FX.
License: GPL-3.0
URL: https://github.com/Jonathon-S/FM1-Blueberry
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/blueberry-0.1.12.fwsc

%description
Blueberry is an eight-track groovebox for the M-VAVE FM-1. It features a wavetable synth, 59 sample-based drum kits and up to 20 voices of polyphony. The sequencer supports 11 sections of up to 16 bars each. Other features include parameter recording, Control All and pressure-sensitive Punch In FX.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.12-1
- update to Wed Dec 30 2026-1