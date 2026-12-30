# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SQ-80.webp

Name: fm1-SQ-80
Version: 128
Release: 1.test%{?dist}
Summary: An unofficial Ensoniq SQ-80, written from scratch: three wavetable oscillators, a resonant 4-pole filter, four envelopes and three LFOs per voice, eight voices, effects, an arpeggiator and a sequencer. 75 waves and 40 programs of its own; load your own SQ-80 ROMs and SysEx banks if you have them.
License: MIT
URL: https://github.com/leonardolopezchavira/sq80-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sq80-128-test.fwsc

%description
An unofficial Ensoniq SQ-80, written from scratch: three wavetable oscillators, a resonant 4-pole filter, four envelopes and three LFOs per voice, eight voices, effects, an arpeggiator and a sequencer. 75 waves and 40 programs of its own; load your own SQ-80 ROMs and SysEx banks if you have them.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 128-1.test
- update to Wed Dec 30 2026-1