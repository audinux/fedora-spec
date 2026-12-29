# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# fm1-F8_Tracker.png

Name: fm1-F8_Tracker
Version: 0.1.6
Release: 1%{?dist}
Summary: An M8-inspired tracker for the FM-1: songs, chains, phrases, tables and instruments on its keyboard, knobs and screen. Live keyboard recording, performance mode, wavetable, FM, drum and chord synths, sampler playback, and MIDI over USB and Bluetooth, with 8 track sequencing of hardware gear.
License: GPL-3.0
URL: https://github.com/KidElectric/f8-tracker
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/f8tracker-0.1.6.fwsc

%description
An M8-inspired tracker for the FM-1: songs, chains, phrases, tables and instruments on its keyboard, knobs and screen. Live keyboard recording, performance mode, wavetable, FM, drum and chord synths, sampler playback, and MIDI over USB and Bluetooth, with 8 track sequencing of hardware gear.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.6-1
- update to Tue Dec 29 2026-1