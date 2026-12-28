# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-DFD_ACID_ENGINE_2.webp

Name: fm1-DFD_ACID_ENGINE_2
Version: 1.0.2
Release: 1%{?dist}
Summary: Two mono synths whose lines answer each other: press ARP and one voice plays where the other is silent. Every note is an asteroid that hits a planet on the beat. 10 styles, 24 sounds, drums, four patterns with a song, a step page, undo. Turn CUT and RES and play it.
License: GPL-3.0
URL: https://github.com/drophlex/DFD-ACID-ENGINE-2-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dfdacidengine2-1.0.2.fwsc

%description
Two mono synths whose lines answer each other: press ARP and one voice plays where the other is silent. Every note is an asteroid that hits a planet on the beat. 10 styles, 24 sounds, drums, four patterns with a song, a step page, undo. Turn CUT and RES and play it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Mon Dec 28 2026-1