# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DARK-1.webp

Name: fm1-DARK-1
Version: 1.0.7
Release: 1%{?dist}
Summary: Dark-music firmware for the FM-1: 21 genres, 210 pieces, dark techno to dark ambient and darkwave. Wander evolves it on its own. Arp, Dice, step editor, new visuals, simpler settings, bigger text. Works on older and newer FM-1s (both flash chips).
License: GPL-3.0
URL: https://github.com/sparky480v/Dark-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dark1-1.0.7.fwsc

%description
Dark-music firmware for the FM-1: 21 genres, 210 pieces, dark techno to dark ambient and darkwave. Wander evolves it on its own. Arp, Dice, step editor, new visuals, simpler settings, bigger text. Works on older and newer FM-1s (both flash chips).

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.7-1
- update to Wed Dec 30 2026-1