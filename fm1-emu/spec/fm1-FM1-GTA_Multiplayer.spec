# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1-GTA_Multiplayer.webp

Name: fm1-FM1-GTA_Multiplayer
Version: 0.2.2
Release: 1%{?dist}
Summary: Multiplayer open-world top-down crime game (Out on Parole) for the M-VAVE FM-1. Includes a 64x64 coastal city, vehicles, 5-star cops, 4-station FM synth radio, Wi-Fi menu (EDIT), Home Wi-Fi LAN, routerless MODE JANK ad-hoc play, and browser cross-play.
License: GPL-3.0
URL: https://github.com/mlwilki/FM1_GTA_multiplayer
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1gtamultiplayer-0.2.2.fwsc

%description
Multiplayer open-world top-down crime game (Out on Parole) for the M-VAVE FM-1. Includes a 64x64 coastal city, vehicles, 5-star cops, 4-station FM synth radio, Wi-Fi menu (EDIT), Home Wi-Fi LAN, routerless MODE JANK ad-hoc play, and browser cross-play.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.2-1
- update to Wed Dec 30 2026-1