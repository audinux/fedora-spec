# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Minimalism.webp

Name: fm1-Minimalism
Version: 0.1
Release: 1%{?dist}
Summary: Minimal music by the rules of Terry Riley's In C: 16 players and a pulse, each on its own MIDI channel. The white keys are the players: tap one to move it on, hold for HOLD. A web app sends In C or any MIDI file cut into fragments. 30 cheap-90s-keyboard sounds, 4 drum kits, 8 ensembles.
License: GPL-3.0
URL: https://github.com/wiggismodular/minimalism
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/minimalism-0.1.fwsc

%description
Minimal music by the rules of Terry Riley's In C: 16 players and a pulse, each on its own MIDI channel. The white keys are the players: tap one to move it on, hold for HOLD. A web app sends In C or any MIDI file cut into fragments. 30 cheap-90s-keyboard sounds, 4 drum kits, 8 ensembles.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1