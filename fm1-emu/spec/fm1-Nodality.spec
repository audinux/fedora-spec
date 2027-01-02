# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Nodality.webp

Name: fm1-Nodality
Version: 0.2.05
Release: 1%{?dist}
Summary: A four-track groovebox built on SLOOP: three synths and a drum machine, plus nodes. Each node is a small sequence that moves one effect or setting: filter, pitch, crush, chords, arp, level, pan. Stack up to 16, set how strong each one is and change their order while it plays.
License: GPL-3.0
URL: https://github.com/dnbattley/FM1-Nodality
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nodality-0.2.05.fwsc

%description
A four-track groovebox built on SLOOP: three synths and a drum machine, plus nodes. Each node is a small sequence that moves one effect or setting: filter, pitch, crush, chords, arp, level, pan. Stack up to 16, set how strong each one is and change their order while it plays.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 0.2.05-1
- update to Sat Jan 02 2027-1