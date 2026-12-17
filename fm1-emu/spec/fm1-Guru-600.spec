# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Guru-600.webp

Name: fm1-Guru-600
Version: 1.9.0
Release: 1%{?dist}
Summary: Updating from 1.6 or older? Install from the Guru-600 website or GitHub. FM-1 becomes Prophet-600. New in 1.9: a tuning for each drum, a continuous waveform, a Bluetooth MIDI keyboard on the FM-1. 8 projects, 126 patterns, songs, chord follow; wireless: MIDI over Wi-Fi, Bluetooth MIDI, Ableton…
License: GPL-3.0
URL: https://github.com/MarcGoudy/guru-600/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/guru600-1.9.0+0d002b61.fwsc

%description
Updating from 1.6 or older? Install from the Guru-600 website or GitHub. FM-1 becomes Prophet-600. New in 1.9: a tuning for each drum, a continuous waveform, a Bluetooth MIDI keyboard on the FM-1. 8 projects, 126 patterns, songs, chord follow; wireless: MIDI over Wi-Fi, Bluetooth MIDI, Ableton…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9.0-1
- update to Thu Dec 17 2026-1