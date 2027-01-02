# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Overfall_FM.webp

Name: fm1-Overfall_FM
Version: 1.0.1
Release: 1%{?dist}
Summary: A live groovebox for the FM-1, a smaller Overfall: build a groove track by track, the composer writes each part when you ask, edit steps live on the keys, save patterns and chain them into a song. Overfall's sounds, kits and styles, on Felucca.
License: GPL-3.0
URL: https://github.com/delirioux/overfall-fm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/overfallfm-1.0.1.fwsc

%description
A live groovebox for the FM-1, a smaller Overfall: build a groove track by track, the composer writes each part when you ask, edit steps live on the keys, save patterns and chain them into a song. Overfall's sounds, kits and styles, on Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Sat Jan 02 2027-1