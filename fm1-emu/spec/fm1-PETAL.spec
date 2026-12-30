# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PETAL.webp

Name: fm1-PETAL
Version: 0.8.6
Release: 1%{?dist}
Summary: An Ableton Live controller: PLAY and REC run Live's transport, the knobs follow the selected device, tracks and scenes step and launch, key and tempo stay in sync. It plays chords from eleven buttons you shape, a bass line and Euclidean drums, each on its own MIDI channel. MIDI only.
License: GPL-3.0
URL: https://github.com/killerboof/petal-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/petal-0.8.6.fwsc

%description
An Ableton Live controller: PLAY and REC run Live's transport, the knobs follow the selected device, tracks and scenes step and launch, key and tempo stay in sync. It plays chords from eleven buttons you shape, a bass line and Euclidean drums, each on its own MIDI channel. MIDI only.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.6-1
- update to Wed Dec 30 2026-1