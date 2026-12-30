# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TALA.webp

Name: fm1-TALA
Version: 1.3
Release: 1%{?dist}
Summary: Play 13 instruments over a shruti box, tanpura drones and 20 tabla rhythms. Record melodies and overdubs, or link two FM-1s over Wi-Fi to trade solos, share phrases and cue fills together.
License: MPL-2.0
URL: https://github.com/krachmaninoff/TALA-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tla-1.3.fwsc

%description
Play 13 instruments over a shruti box, tanpura drones and 20 tabla rhythms. Record melodies and overdubs, or link two FM-1s over Wi-Fi to trade solos, share phrases and cue fills together.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Wed Dec 30 2026-1