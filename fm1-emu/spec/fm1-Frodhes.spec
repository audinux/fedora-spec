# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Frodhes.webp

Name: fm1-Frodhes
Version: 0.9.20
Release: 1%{?dist}
Summary: Physically modelled electric pianos (tine and reed types), vibraphone and marimba. No samples. 14 voices, drive, tremolo or wah, phaser, chorus, delay and reverb, tap tempo and MIDI clock, an arpeggiator, a sequencer, scales and presets.
License: GPL-3.0
URL: https://github.com/leonardoMirabal/frodhes
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/frodhes-0.9.20.fwsc

%description
Physically modelled electric pianos (tine and reed types), vibraphone and marimba. No samples. 14 voices, drive, tremolo or wah, phaser, chorus, delay and reverb, tap tempo and MIDI clock, an arpeggiator, a sequencer, scales and presets.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.20-1
- update to Sat Dec 19 2026-1