# Status: active
# Tag: Firmware, Chords
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-INSERT_COIN.webp

Name: fm1-INSERT_COIN
Version: 0.10.0
Release: 1%{?dist}
Summary: A chiptune chord player with an 80s arcade shooter that plays along: game-style chord levels on the black keys, a melody that always fits on the white keys, every key fires your ship. Combo on the beat, sound effects in key and time, boss waves that raise the key, an attract mode, Game Boy style…
License: GPL-3.0
URL: https://github.com/swtdr34mz-afk/INSERT_COIN
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/insertcoin-0.10.0.fwsc

%description
A chiptune chord player with an 80s arcade shooter that plays along: game-style chord levels on the black keys, a melody that always fits on the white keys, every key fires your ship. Combo on the beat, sound effects in key and time, boss waves that raise the key, an attract mode, Game Boy style…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.10.0-1
- update to Wed Dec 30 2026-1