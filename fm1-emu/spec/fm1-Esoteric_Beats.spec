# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Esoteric_Beats.png

Name: fm1-Esoteric_Beats
Version: 1.0
Release: 1%{?dist}
Summary: A gothic drum and bass machine. Six kits, a hit on every key: crypt, jazz, rock, medieval siege. Ten basses. Seven Rites raise a beat for you, then twist or bury it. PUMP: the kick pushes the bass down. 64 patterns, songs. Sister to GRAVEDRIFT, from GHOULBOX by Jason Persinger, on Felucca.
License: GPL-3.0
URL: https://github.com/SammiBabe666/esotericbeats-a-gravedrift-machine
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/esotericbeats-1.0.fwsc

%description
A gothic drum and bass machine. Six kits, a hit on every key: crypt, jazz, rock, medieval siege. Ten basses. Seven Rites raise a beat for you, then twist or bury it. PUMP: the kick pushes the bass down. 64 patterns, songs. Sister to GRAVEDRIFT, from GHOULBOX by Jason Persinger, on Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Fri Jan 01 2027-1