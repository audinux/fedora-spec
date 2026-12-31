# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Rasterbloom.webp

Name: fm1-Rasterbloom
Version: 1.0
Release: 1%{?dist}
Summary: A video synthesizer that makes no sound: the FM-1 sends its picture to a computer as a USB camera. Play 36 picture sources on two layers, throw effects on the black keys, and let a 16-step sequencer hit on the beat, with LFOs, a pattern that grows by itself and eight scenes.
License: GPL-3.0
URL: https://github.com/hacha/rasterbloom
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rasterbloom-1.0.fwsc

%description
A video synthesizer that makes no sound: the FM-1 sends its picture to a computer as a USB camera. Play 36 picture sources on two layers, throw effects on the black keys, and let a 16-step sequencer hit on the beat, with LFOs, a pattern that grows by itself and eight scenes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Thu Dec 31 2026-1