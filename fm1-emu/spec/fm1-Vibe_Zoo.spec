# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Vibe_Zoo.webp

Name: fm1-Vibe_Zoo
Version: 1.3.1
Release: 1%{?dist}
Summary: Dance music loops from seven animals: house, indie dance, tech house, techno, acid, funk and disco, and Latin tech house. Press play, add a bass, and you have a loop in a minute, always in key. Every step and sound can be edited. 48 clips.
License: MPL-2.0
URL: https://github.com/hiddenforest-ent/vibe-zoo
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/vibezoo-1.3.1.fwsc

%description
Dance music loops from seven animals: house, indie dance, tech house, techno, acid, funk and disco, and Latin tech house. Press play, add a bass, and you have a loop in a minute, always in key. Every step and sound can be edited. 48 clips.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.1-1
- update to Thu Dec 31 2026-1