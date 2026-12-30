# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-game-sfx.webp

Name: fm1-game-sfx
Version: 1.2
Release: 1%{?dist}
Summary: Sound effects for video games: 304 sounds in 19 banks, with cyberpunk weapons, spells and fantasy among them. Generate new ones from 32 kinds, mutate them, change three layers, draw your own waveform and keep 32 on the FM-1. Every sound is synthesised as it plays. With an 8-track sequencer.
License: MIT
URL: https://github.com/Rellim7/game-sfx
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gamesfx-1.2.fwsc

%description
Sound effects for video games: 304 sounds in 19 banks, with cyberpunk weapons, spells and fantasy among them. Generate new ones from 32 kinds, mutate them, change three layers, draw your own waveform and keep 32 on the FM-1. Every sound is synthesised as it plays. With an 8-track sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1