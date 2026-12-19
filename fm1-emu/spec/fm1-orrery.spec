# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-orrery.webp

Name: fm1-orrery
Version: 1.3.0
Release: 1%{?dist}
Summary: Watch six operators move as you play. Explore 21 instruments with five versions each, including five drum kits. Layer beats and melodies on a four-track looper that saves itself. Record stereo sound over USB, import DX7 patches and shape them with six effects, an arpeggiator and an LFO.
License: GPL-3.0
URL: https://github.com/itsmikato/orrery/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orrery-1.3.0.fwsc

%description
Watch six operators move as you play. Explore 21 instruments with five versions each, including five drum kits. Layer beats and melodies on a four-track looper that saves itself. Record stereo sound over USB, import DX7 patches and shape them with six effects, an arpeggiator and an LFO.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.0-1
- update to Sat Dec 19 2026-1