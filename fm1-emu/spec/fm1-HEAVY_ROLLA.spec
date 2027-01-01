# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HEAVY_ROLLA.webp

Name: fm1-HEAVY_ROLLA
Version: 1.2.0
Release: 1%{?dist}
Summary: Drive your futuristic battle-tank over a vector landscape of 180 breakbeats. Every hill is a break: park on it to loop it, or roll between hills to chop them up. Smash the keys for 16 punch-in FX, with eight more on the knobs. After installing, load the beats once from its web page.
License: GPL-3.0
URL: https://github.com/gonucleartechno/heavyrolla
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/heavyrolla-1.2.0.fwsc

%description
Drive your futuristic battle-tank over a vector landscape of 180 breakbeats. Every hill is a break: park on it to loop it, or roll between hills to chop them up. Smash the keys for 16 punch-in FX, with eight more on the knobs. After installing, load the beats once from its web page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Fri Jan 01 2027-1