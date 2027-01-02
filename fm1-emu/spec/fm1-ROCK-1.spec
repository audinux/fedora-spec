# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ROCK-1.webp

Name: fm1-ROCK-1
Version: 1.0.6
Release: 1%{?dist}
Summary: Play guitar with a virtual rock band. Generate full songs. Export MIDI files. Choose from 22 rock styles and follow the chords and solo guide on your FM-1. Download multitrack MIDI and print chord sheets with PC Song Manager. Press SEL + PLAY for a rock jukebox with Smart DJ.
License: GPL-3.0
URL: https://github.com/youlsaion/ROCK-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rock1-1.0.6.fwsc

%description
Play guitar with a virtual rock band. Generate full songs. Export MIDI files. Choose from 22 rock styles and follow the chords and solo guide on your FM-1. Download multitrack MIDI and print chord sheets with PC Song Manager. Press SEL + PLAY for a rock jukebox with Smart DJ.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.6-1
- update to Sat Jan 02 2027-1