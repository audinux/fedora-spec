# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HYDRA.webp

Name: fm1-HYDRA
Version: 0.2
Release: 1%{?dist}
Summary: A library of liquids to layer on drums and synths: 52 scenes of drips, rain, streams, waves, ringing glasses, fizz and mud, each played as a physical gesture in tune with the key. Per-voice ADSR, drive, filter, delay, reverb, an arpeggiator and an 8-pattern sequencer on MIDI clock.
License: MPL-2.0
URL: https://github.com/KOOBCeW/hydra
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hydra-0.2.fwsc

%description
A library of liquids to layer on drums and synths: 52 scenes of drips, rain, streams, waves, ringing glasses, fizz and mud, each played as a physical gesture in tune with the key. Per-voice ADSR, drive, filter, delay, reverb, an arpeggiator and an 8-pattern sequencer on MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2-1
- update to Wed Dec 30 2026-1