# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Little_Keys.webp

Name: fm1-Little_Keys
Version: 2.1
Release: 1%{?dist}
Summary: Light-up piano teacher with on-device Falling Notes piano roll, 22 built-in + 16 uploadable songs, picture icons, rainbow stickers, 19 dry/sculpted piano voices, backing chords, Learn/Demo/Echo/Finish-the-Line/Simon-Says, Memorize, metronome, stars, Duet Xkey mode, .mid/.wav export & BLE MIDI.
License: MPL-2.0
URL: https://github.com/hsingh23/fm1-littlekeys
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/littlekeys-2.1.fwsc

%description
Light-up piano teacher with on-device Falling Notes piano roll, 22 built-in + 16 uploadable songs, picture icons, rainbow stickers, 19 dry/sculpted piano voices, backing chords, Learn/Demo/Echo/Finish-the-Line/Simon-Says, Memorize, metronome, stars, Duet Xkey mode, .mid/.wav export & BLE MIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1-1
- update to Wed Dec 30 2026-1