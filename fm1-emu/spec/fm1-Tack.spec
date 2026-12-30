# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tack.webp

Name: fm1-Tack
Version: 0.15.0
Release: 1%{?dist}
Summary: A seven-voice drum synth on the LXR firmware's engine. Its step sequencer has per-lane length and direction. Steps have parameter locks, chance and pass conditions, so one pattern can change from pass to pass. It loads LXR-02 .SND kits, sends 10 channels of USB audio and syncs to MIDI clock.
License: GPL-3.0
URL: https://github.com/oikoaudio/tack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tack-0.15.0.fwsc

%description
A seven-voice drum synth on the LXR firmware's engine. Its step sequencer has per-lane length and direction. Steps have parameter locks, chance and pass conditions, so one pattern can change from pass to pass. It loads LXR-02 .SND kits, sends 10 channels of USB audio and syncs to MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.15.0-1
- update to Wed Dec 30 2026-1