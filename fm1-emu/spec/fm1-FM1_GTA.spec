# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_GTA.webp

Name: fm1-FM1_GTA
Version: 0.7.0
Release: 1%{?dist}
Summary: Open-world top-down crime game (Out on Parole) for the M-VAVE FM-1. Features a 64x64 coastal city with day/night cycle, 4-level zoom, 10 vehicle types, 4 weapons, 5-star police and helicopter chases, 3D-style carjacking and arrest cutscenes, 5 Walt story missions, Pawn Kings gun shop, Respray…
License: GPL-3.0
URL: https://github.com/mlwilki/FM1_GTA
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1gta-0.7.0.fwsc

%description
Open-world top-down crime game (Out on Parole) for the M-VAVE FM-1. Features a 64x64 coastal city with day/night cycle, 4-level zoom, 10 vehicle types, 4 weapons, 5-star police and helicopter chases, 3D-style carjacking and arrest cutscenes, 5 Walt story missions, Pawn Kings gun shop, Respray…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7.0-1
- update to Wed Dec 30 2026-1