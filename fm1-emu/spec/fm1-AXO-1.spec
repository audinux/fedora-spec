# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AXO-1.webp

Name: fm1-AXO-1
Version: 2.6
Release: 1%{?dist}
Summary: An axolotl plays dance music it makes up as it goes: dub, techno, psy-trance, drum & bass, electro and ambient. It starts on its own and never plays the same set twice. Join in with a DJ filter, eleven held effects, and a player on every white key.
License: GPL-3.0
URL: https://github.com/bwzuk/axo-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/axo1-2.6.fwsc

%description
An axolotl plays dance music it makes up as it goes: dub, techno, psy-trance, drum & bass, electro and ambient. It starts on its own and never plays the same set twice. Join in with a DJ filter, eleven held effects, and a player on every white key.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 2.6-1
- update to Thu Dec 31 2026-1