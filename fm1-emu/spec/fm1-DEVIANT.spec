# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DEVIANT.webp

Name: fm1-DEVIANT
Version: 0.6
Release: 1%{?dist}
Summary: A playable four-voice synth on 16 Plaits-style engines: filter, ADSR or low pass gate, LFO, cycling envelope, 8-slot mod matrix, chorus/phaser/flanger/drive/crush, delay and reverb, arpeggiator, 64-step sequencer with GENERATE, 128 presets, velocity and pressure, full MIDI in and out.
License: GPL-3.0
URL: https://github.com/aastaneh/deviant
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/deviant-0.6.fwsc

%description
A playable four-voice synth on 16 Plaits-style engines: filter, ADSR or low pass gate, LFO, cycling envelope, 8-slot mod matrix, chorus/phaser/flanger/drive/crush, delay and reverb, arpeggiator, 64-step sequencer with GENERATE, 128 presets, velocity and pressure, full MIDI in and out.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6-1
- update to Wed Dec 30 2026-1