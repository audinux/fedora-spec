# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# fm1-cozy-fm1-games.webp

Name: fm1-cozy-fm1-games
Version: 0.10.0
Release: 1%{?dist}
Summary: 16-in-1 retro arcade & synth multicart for the M-VAVE FM-1 with 5-tab menu, Audio Engine v3 (7 dynamic YM2151 FM patches + 8-piece 80s PCM drums + full-length OutRun OST), Gorillas (dual-knob), Synth Simon (key LEDs), Synth Hero, 2048, Tetris, OutRun, Arkanoid, Galaga, Frogger, Circus Charlie…
License: GPL-3.0
URL: https://github.com/gaskb/cozy-fm1-games
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/cozyfm1games-0.10.0.fwsc

%description
16-in-1 retro arcade & synth multicart for the M-VAVE FM-1 with 5-tab menu, Audio Engine v3 (7 dynamic YM2151 FM patches + 8-piece 80s PCM drums + full-length OutRun OST), Gorillas (dual-knob), Synth Simon (key LEDs), Synth Hero, 2048, Tetris, OutRun, Arkanoid, Galaga, Frogger, Circus Charlie…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 28 2026 Yann Collette <ycollette.nospam@free.fr> - 0.10.0-1
- update to Mon Dec 28 2026-1