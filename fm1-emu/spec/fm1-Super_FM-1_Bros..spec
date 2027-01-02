# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Super_FM-1_Bros..webp

Name: fm1-Super_FM-1_Bros.
Version: 5.0
Release: 1%{?dist}
Summary: A small NES player for the FM-1. Add your own Super Mario Bros. file and ROM hacks on a web page, then play with the keys: stage select, save states, speedrun timer, 14 characters, cheats and a piano mode with drums. Without a game it is a simple 27-key synth. No game is included.
License: MPL-2.0
URL: https://github.com/andrew-brauer/super-fm1-bros
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/superfm1bros-5.0.fwsc

%description
A small NES player for the FM-1. Add your own Super Mario Bros. file and ROM hacks on a web page, then play with the keys: stage select, save states, speedrun timer, 14 characters, cheats and a piano mode with drums. Without a game it is a simple 27-key synth. No game is included.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 5.0-1
- update to Sat Jan 02 2027-1