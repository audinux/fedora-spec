# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Ruido.webp

Name: fm1-Ruido
Version: 0.9.6
Release: 1%{?dist}
Summary: Ruido is a 4-oscillator drone and noise instrument with overdrive, dual resonant filters, 8 LFOs, and pressure-sensitive keybed effects. Built as a dry stereo source for live performance, FX pedals, and modular rigs, with USB audio, external MIDI, a pressure looper, and a random patch generator.
License: GPL-3.0
URL: https://github.com/miguelhd/ruido
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ruido-0.9.6.fwsc

%description
Ruido is a 4-oscillator drone and noise instrument with overdrive, dual resonant filters, 8 LFOs, and pressure-sensitive keybed effects. Built as a dry stereo source for live performance, FX pedals, and modular rigs, with USB audio, external MIDI, a pressure looper, and a random patch generator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.9.6-1
- update to Fri Jan 01 2027-1