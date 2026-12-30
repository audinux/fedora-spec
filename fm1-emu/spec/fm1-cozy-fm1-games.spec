# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-cozy-fm1-games.webp

Name: fm1-cozy-fm1-games
Version: 0.13.0
Release: 1%{?dist}
Summary: 16-in-1 retro arcade & synth multicart for the M-VAVE FM-1 with 5-tab menu, persistent global audio and control settings, Audio Engine v3 (7 dynamic YM2151 FM patches + 8-piece 80s PCM drums + full-length OutRun OST), Gorillas (dual-knob), Synth Simon (key LEDs), Synth Hero, 2048, Tetris, OutRun…
License: GPL-3.0
URL: https://github.com/gaskb/cozy-fm1-games
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/cozyfm1games-0.13.0.fwsc

%description
16-in-1 retro arcade & synth multicart for the M-VAVE FM-1 with 5-tab menu, persistent global audio and control settings, Audio Engine v3 (7 dynamic YM2151 FM patches + 8-piece 80s PCM drums + full-length OutRun OST), Gorillas (dual-knob), Synth Simon (key LEDs), Synth Hero, 2048, Tetris, OutRun…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.13.0-1
- update to Wed Dec 30 2026-1