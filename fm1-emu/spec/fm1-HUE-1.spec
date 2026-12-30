# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HUE-1.webp

Name: fm1-HUE-1
Version: 0.2.1
Release: 1%{?dist}
Summary: Learn music from zero on the FM-1. 32 short lessons, from what a sound is to a track of your own, then 31 songs to learn and 8 full mixes to build layer by layer. Every note has its own colour. Stars for each lesson, and a wrong note never ends it.
License: MPL-2.0
URL: https://github.com/ghaliela/hue-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hue1-0.2.1.fwsc

%description
Learn music from zero on the FM-1. 32 short lessons, from what a sound is to a track of your own, then 31 songs to learn and 8 full mixes to build layer by layer. Every note has its own colour. Stars for each lesson, and a wrong note never ends it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.1-1
- update to Wed Dec 30 2026-1