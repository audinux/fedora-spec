# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Mighty_Arcade.webp

Name: fm1-Mighty_Arcade
Version: 1.0
Release: 1%{?dist}
Summary: Mighty Arcade is 18 music-making games each built around a generative sequencer. Chess, Solitaire, Retro Games and more. The board, cards, balls and baddies all work together to make music while you play.
License: MPL-2.0
URL: https://github.com/NickCulbertson/FM1-Mighty-Arcade
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mightyarcade-1.0.fwsc

%description
Mighty Arcade is 18 music-making games each built around a generative sequencer. Chess, Solitaire, Retro Games and more. The board, cards, balls and baddies all work together to make music while you play.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1