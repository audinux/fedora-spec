# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-FMini-1
Version: 2.6.0
Release: 1%{?dist}
Summary: A three-oscillator monosynth in the spirit of the classic Moogs: a 24 dB/octave ladder filter, two contours, 100 factory patches, an arpeggiator, a sequencer and MIDI. Built on Felucca.
License: GPL-3.0
URL: https://github.com/ruppert/fmini-1/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmini-2.6.0.fwsc

%description
A three-oscillator monosynth in the spirit of the classic Moogs: a 24 dB/octave ladder filter, two contours, 100 factory patches, an arpeggiator, a sequencer and MIDI. Built on Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 2.6.0-1
- update to Mon Dec 14 2026-1