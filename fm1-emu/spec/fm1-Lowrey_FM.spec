# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Lowrey_FM.webp

Name: fm1-Lowrey_FM
Version: 1.3
Release: 1.beta%{?dist}
Summary: A Lowrey home-organ firmware: three organ banks, a wavetable bank, a Pocket Piano bank and OMNI, an Omnichord with a strum plate, plus a rhythm unit with built-in beats, a Volca-style drum sequencer and an automatic bass. Reverb, tape echo and tape warmth after FMEL-1. Note sequencer, MIDI in and…
License: GPL-3.0
URL: https://github.com/dialAdrone/Lowrey-FM-v-1.0
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lowreyfmv11-1.3-beta.fwsc

%description
A Lowrey home-organ firmware: three organ banks, a wavetable bank, a Pocket Piano bank and OMNI, an Omnichord with a strum plate, plus a rhythm unit with built-in beats, a Volca-style drum sequencer and an automatic bass. Reverb, tape echo and tape warmth after FMEL-1. Note sequencer, MIDI in and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1.beta
- update to Thu Dec 17 2026-1