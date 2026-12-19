# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Ruido.webp

Name: fm1-Ruido
Version: 0.9.4
Release: 1%{?dist}
Summary: Ruido is a 4-oscillator drone and noise synth with coupled voices, dual resonant filters, 8 LFOs, saved scenes with morphing, and pressure-sensitive punch-in effects. Built as a dry stereo source for FX pedals and modular rigs, now with TRS/USB MIDI input and a random patch generator in v0.9.
License: GPL-3.0
URL: https://github.com/miguelhd/ruido
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ruido-0.9.4.fwsc

%description
Ruido is a 4-oscillator drone and noise synth with coupled voices, dual resonant filters, 8 LFOs, saved scenes with morphing, and pressure-sensitive punch-in effects. Built as a dry stereo source for FX pedals and modular rigs, now with TRS/USB MIDI input and a random patch generator in v0.9.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.4-1
- update to Sat Dec 19 2026-1