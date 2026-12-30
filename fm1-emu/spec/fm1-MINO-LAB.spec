# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MINO-LAB.webp

Name: fm1-MINO-LAB
Version: 0.3
Release: 1%{?dist}
Summary: A generative synth in a maze, inspired by Moog's Labyrinth. Sine and triangle oscillators with FM, ring mod and noise feed a wavefolder and filter, in series or parallel. Two 8-step sequencers rewrite themselves as they play while Theseus and the Minotaur walk the steps. Drives synths over MIDI.
License: GPL-3.0
URL: https://github.com/salamattder/mino-lab
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/minolab-0.3.fwsc

%description
A generative synth in a maze, inspired by Moog's Labyrinth. Sine and triangle oscillators with FM, ring mod and noise feed a wavefolder and filter, in series or parallel. Two 8-step sequencers rewrite themselves as they play while Theseus and the Minotaur walk the steps. Drives synths over MIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Wed Dec 30 2026-1