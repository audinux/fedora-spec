# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-NYMA.webp

Name: fm1-NYMA
Version: 2.3
Release: 1%{?dist}
Summary: A drone-powered ambient machine with 20 evolving moods and 4 voices. Record notes in a hand-cranked music box and let them loop, adapt to the drone or take unexpected turns. Add self-playing pads, granular layers, atmospheric textures and tape-worn warmth. AUTO plays it all by itself.
License: GPL-3.0
URL: https://github.com/Tentacletunes/nyma
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nyma-2.3.fwsc

%description
A drone-powered ambient machine with 20 evolving moods and 4 voices. Record notes in a hand-cranked music box and let them loop, adapt to the drone or take unexpected turns. Add self-playing pads, granular layers, atmospheric textures and tape-worn warmth. AUTO plays it all by itself.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3-1
- update to Thu Dec 17 2026-1