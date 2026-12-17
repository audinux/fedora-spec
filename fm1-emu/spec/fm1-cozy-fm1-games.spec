# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-cozy-fm1-games.webp

Name: fm1-cozy-fm1-games
Version: 0.9.4
Release: 1%{?dist}
Summary: 13-in-1 retro arcade multicart for the M-VAVE FM-1: Snake, Tetris, Arkanoid, OutRun (FM+drums OST), Synth Hero, Frogger, Galaga, Pac-Man, Dino Run, Flappy Bird, Circus Charlie, Lady Bug, and Dig Dug — with per-game LEDs and saved high scores.
License: GPL-3.0
URL: https://github.com/gaskb/cozy-fm1-games
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/cozyfm1games-0.9.4.fwsc

%description
13-in-1 retro arcade multicart for the M-VAVE FM-1: Snake, Tetris, Arkanoid, OutRun (FM+drums OST), Synth Hero, Frogger, Galaga, Pac-Man, Dino Run, Flappy Bird, Circus Charlie, Lady Bug, and Dig Dug — with per-game LEDs and saved high scores.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.4-1
- update to Thu Dec 17 2026-1