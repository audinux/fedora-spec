# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DEAF.webp

Name: fm1-DEAF
Version: 1.0
Release: 1.beta3%{?dist}
Summary: Hip-hop chord firmware, built on Felucca. CoralFlower-style chord mode on the home screen, every Felucca synth and sound, hip-hop drum kits, and a BUNKER zombie interface that moves to the beat. Beta.
License: GPL-3.0
URL: https://github.com/gilhorevai/DEAF
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/deaf-1.0-beta3.fwsc

%description
Hip-hop chord firmware, built on Felucca. CoralFlower-style chord mode on the home screen, every Felucca synth and sound, hip-hop drum kits, and a BUNKER zombie interface that moves to the beat. Beta.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1.beta3
- update to Sat Jan 02 2027-1