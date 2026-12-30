# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_Pocket_Tutor.webp

Name: fm1-FM1_Pocket_Tutor
Version: 0.7
Release: 1%{?dist}
Summary: A study firmware: the keys light up to show where to play. A lessons page in Chrome teaches notes, scales, chords and real songs section by section, and imports your own chord sheets (ChordPro). Plays through FM6, six-operator FM with SAVE for your own presets.
License: GPL-3.0
URL: https://github.com/wellingtonsaam/fm1-pocket-tutor
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1pockettutor-0.7.fwsc

%description
A study firmware: the keys light up to show where to play. A lessons page in Chrome teaches notes, scales, chords and real songs section by section, and imports your own chord sheets (ChordPro). Plays through FM6, six-operator FM with SAVE for your own presets.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7-1
- update to Wed Dec 30 2026-1