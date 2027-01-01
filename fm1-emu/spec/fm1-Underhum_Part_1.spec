# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Underhum_Part_1.webp

Name: fm1-Underhum_Part_1
Version: 1.1
Release: 1%{?dist}
Summary: A side-view puzzle adventure. One dusk the mountain above Nilo's village stops humming and everyone stands still. Walk, climb, swim and hum on the FM-1's real keys through four chapters of painted jungle, ruins and lake, with his dog Woof beside him. Hints only when you ask.
License: GPL-3.0
URL: https://github.com/saeen007/Underhum-a
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/underhumpart1-1.1.fwsc

%description
A side-view puzzle adventure. One dusk the mountain above Nilo's village stops humming and everyone stands still. Walk, climb, swim and hum on the FM-1's real keys through four chapters of painted jungle, ruins and lake, with his dog Woof beside him. Hints only when you ask.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Fri Jan 01 2027-1