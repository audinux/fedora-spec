# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GR_MM.webp

Name: fm1-GR_MM
Version: 3.0
Release: 1%{?dist}
Summary: Dark ambient, dungeon synth and deathdream firmware: 4 tracks, 7 sound sources, real recorded choirs, tracks that play by themselves, three screen looks, and long tape, granular and reverb effects. Newer FM-1 on GR!MM 1.0–2.0.2? See the install steps on the GR!MM hub page.
License: GPL-3.0
URL: https://github.com/GRiMMBIENT/grimm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/grimm-3.0.fwsc

%description
Dark ambient, dungeon synth and deathdream firmware: 4 tracks, 7 sound sources, real recorded choirs, tracks that play by themselves, three screen looks, and long tape, granular and reverb effects. Newer FM-1 on GR!MM 1.0–2.0.2? See the install steps on the GR!MM hub page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.0-1
- update to Wed Dec 30 2026-1