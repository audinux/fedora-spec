# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-orrery.webp

Name: fm1-orrery
Version: 1.4.1
Release: 1%{?dist}
Summary: Watch six operators move as you play. Explore 21 instruments made for songs, with five versions each, including five drum kits. Lean on a key and the note wavers and opens up. Layer beats and melodies on a four-track looper that saves itself. Record stereo sound over USB, import DX7 patches and…
License: GPL-3.0
URL: https://github.com/itsmikato/orrery/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orrery-1.4.1.fwsc

%description
Watch six operators move as you play. Explore 21 instruments made for songs, with five versions each, including five drum kits. Lean on a key and the note wavers and opens up. Layer beats and melodies on a four-track looper that saves itself. Record stereo sound over USB, import DX7 patches and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.1-1
- update to Mon Dec 21 2026-1