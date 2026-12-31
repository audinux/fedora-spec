# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Phreak.webp

Name: fm1-Phreak
Version: 0.9.220
Release: 1%{?dist}
Summary: Groovebox for the FM-1: an 8-track drum rack with 23 synthesized machines (kicks, snares, metal, industrial) and 3 synth voices (stabs, FM, 303 acid, metal, analog). Deep editing, an advanced step sequencer with its own length, divider and probability per track, parameter locks, ratchets, slides…
License: GPL-3.0
URL: https://github.com/Phreak-o-Mat/Phreak
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/phreak-0.9.220.fwsc

%description
Groovebox for the FM-1: an 8-track drum rack with 23 synthesized machines (kicks, snares, metal, industrial) and 3 synth voices (stabs, FM, 303 acid, metal, analog). Deep editing, an advanced step sequencer with its own length, divider and probability per track, parameter locks, ratchets, slides…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.220-1
- update to Thu Dec 31 2026-1