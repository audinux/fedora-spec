# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-S1Vave
Version: 3.0.1
Release: 1%{?dist}
Summary: An 8-voice dual-oscillator virtual analog tweak synth: SH-101 & 4-pole resonant filters, OSC 2 morph/sync/FM/ring, dual LFOs, phaser, ping-pong delay, BLE MIDI, USB audio IN+OUT, and 64-step sequencer.
License: GPL-3.0
URL: https://github.com/AndrewGG88/S1Vave
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/s1vave-3.0.1.fwsc

%description
An 8-voice dual-oscillator virtual analog tweak synth: SH-101 & 4-pole resonant filters, OSC 2 morph/sync/FM/ring, dual LFOs, phaser, ping-pong delay, BLE MIDI, USB audio IN+OUT, and 64-step sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 3.0.1-1
- update to Tue Dec 29 2026-1