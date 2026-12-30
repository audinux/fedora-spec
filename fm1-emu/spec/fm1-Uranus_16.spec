# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Uranus_16.webp

Name: fm1-Uranus_16
Version: 1.0.2
Release: 1%{?dist}
Summary: A sixteen-voice analog-style polysynth in the spirit of the 1981 Roland Jupiter-8: two VCOs, HPF and a 24/12 dB filter, VOICE DEPTH (one knob for fatter layers, sub octaves or chords), chorus, delay, reverb, arpeggiator, sequencer, split and dual, an early-80s drum machine, MIDI clock and CCs.
License: GPL-3.0
URL: https://github.com/JollyBob66/uranus16
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/uranus16-1.0.2.fwsc

%description
A sixteen-voice analog-style polysynth in the spirit of the 1981 Roland Jupiter-8: two VCOs, HPF and a 24/12 dB filter, VOICE DEPTH (one knob for fatter layers, sub octaves or chords), chorus, delay, reverb, arpeggiator, sequencer, split and dual, an early-80s drum machine, MIDI clock and CCs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1