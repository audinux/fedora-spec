# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Unari.webp

Name: fm1-Unari
Version: 1.0
Release: 1%{?dist}
Summary: A drone you play by tuning it. Six strings at pure ratios: pull one out of tune and it beats, bring it back and it stands still. 22 drones, from tanpuras and ragas to bowls, chant and a furnace, with strikes, echo and reverb. Plays MIDI gear, and Just Friends through a monome crow.
License: GPL-3.0
URL: https://github.com/Rastapopolix/unari
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/unari-1.0.fwsc

%description
A drone you play by tuning it. Six strings at pure ratios: pull one out of tune and it beats, bring it back and it stands still. 22 drones, from tanpuras and ragas to bowls, chant and a furnace, with strikes, echo and reverb. Plays MIDI gear, and Just Friends through a monome crow.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Sat Jan 02 2027-1