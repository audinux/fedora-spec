# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Guru-600.webp

Name: fm1-Guru-600
Version: 1.10.0
Release: 1%{?dist}
Summary: Updating from 1.6 or older? Install from the Guru-600 website or GitHub. FM-1 becomes Prophet-600. New in 1.10: six tracks, a six-column mixer, MIDI on six channels. 8 projects, 126 patterns, songs, chord follow, drum tuning; MIDI over Wi-Fi, Bluetooth MIDI and keyboard, Ableton Link. 322 sounds…
License: GPL-3.0
URL: https://github.com/MarcGoudy/guru-600/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/guru600-1.10.0.fwsc

%description
Updating from 1.6 or older? Install from the Guru-600 website or GitHub. FM-1 becomes Prophet-600. New in 1.10: six tracks, a six-column mixer, MIDI on six channels. 8 projects, 126 patterns, songs, chord follow, drum tuning; MIDI over Wi-Fi, Bluetooth MIDI and keyboard, Ableton Link. 322 sounds…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.10.0-1
- update to Wed Dec 30 2026-1