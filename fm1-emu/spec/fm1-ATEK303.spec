# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ATEK303.webp

Name: fm1-ATEK303
Version: 1.7.3
Release: 1%{?dist}
Summary: A TB-303 style acid synth with its own pattern generator: press PLAY and a line plays. Step sequencer with step locks, loops, EUCLID and TURING, 46 scales, 14 oscillators, two LFOs, drive, chorus, phaser, delay and reverb. Two banks of 64 patterns, MIDI in, out and clock, and a web editor.
License: GPL-3.0
URL: https://github.com/animatek/FM1-Animatek
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/atek303-1.7.3.fwsc

%description
A TB-303 style acid synth with its own pattern generator: press PLAY and a line plays. Step sequencer with step locks, loops, EUCLID and TURING, 46 scales, 14 oscillators, two LFOs, drive, chorus, phaser, delay and reverb. Two banks of 64 patterns, MIDI in, out and clock, and a web editor.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.3-1
- update to Wed Dec 30 2026-1