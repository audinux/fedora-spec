# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ruido.webp

Name: fm1-Ruido
Version: 0.9.5
Release: 1%{?dist}
Summary: Ruido is a 4-oscillator drone and noise synth with coupled voices, dual resonant filters, 8 LFOs, scene morphing, and pressure-sensitive keybed effects. Built as a dry stereo source for FX pedals and modular rigs, with TRS/USB MIDI input, a 20-key pressure looper, and a random patch generator.
License: GPL-3.0
URL: https://github.com/miguelhd/ruido
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ruido-0.9.5.fwsc

%description
Ruido is a 4-oscillator drone and noise synth with coupled voices, dual resonant filters, 8 LFOs, scene morphing, and pressure-sensitive keybed effects. Built as a dry stereo source for FX pedals and modular rigs, with TRS/USB MIDI input, a 20-key pressure looper, and a random patch generator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.5-1
- update to Wed Dec 30 2026-1