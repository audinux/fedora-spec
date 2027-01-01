# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Uranus_16.webp

Name: fm1-Uranus_16
Version: 1.1.0
Release: 1%{?dist}
Summary: A sixteen-voice analog-style polysynth in the spirit of the 1981 Roland Jupiter-8, with a sound editor and library in your browser. Two VCOs, 24/12 dB filter, VOICE DEPTH, chorus, flanger, delay, reverb, arpeggiator, sequencer, split and dual, early-80s drum machine, MIDI clock and CCs.
License: GPL-3.0
URL: https://github.com/JollyBob66/uranus16
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/uranus16-1.1.0.fwsc

%description
A sixteen-voice analog-style polysynth in the spirit of the 1981 Roland Jupiter-8, with a sound editor and library in your browser. Two VCOs, 24/12 dB filter, VOICE DEPTH, chorus, flanger, delay, reverb, arpeggiator, sequencer, split and dual, early-80s drum machine, MIDI clock and CCs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Fri Jan 01 2027-1