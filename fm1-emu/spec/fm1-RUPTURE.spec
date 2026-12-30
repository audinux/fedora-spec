# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RUPTURE.webp

Name: fm1-RUPTURE
Version: 2.1.5
Release: 1%{?dist}
Summary: A monophonic bass synth on Cycle Exchange Synthesis: two sub-oscillators, a ladder filter, Channel EQ, eight effects from MOSFET drive to octave fuzz, a step sequencer up to 128 steps and an arpeggiator.
License: GPL-3.0
URL: https://github.com/SikkenWorks/RUPTURE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rupture-2.1.5.fwsc

%description
A monophonic bass synth on Cycle Exchange Synthesis: two sub-oscillators, a ladder filter, Channel EQ, eight effects from MOSFET drive to octave fuzz, a step sequencer up to 128 steps and an arpeggiator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.5-1
- update to Wed Dec 30 2026-1