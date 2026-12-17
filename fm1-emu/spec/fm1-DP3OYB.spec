# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-DP3OYB.webp

Name: fm1-DP3OYB
Version: 1.2.0
Release: 1%{?dist}
Summary: A 6-track performance groovebox enhanced from Felucca. Adds 2 LFOs with sequencer trigs, retriggering envelopes, mixer and track sequencing views with quick-access controls, multi-track note hold, LED-assisted chord-mode, and a redesigned UI optimized for live use.
License: GPL-3.0
URL: https://github.com/DP3OYB/DP3OYB
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dp3oyb-1.2.0.fwsc

%description
A 6-track performance groovebox enhanced from Felucca. Adds 2 LFOs with sequencer trigs, retriggering envelopes, mixer and track sequencing views with quick-access controls, multi-track note hold, LED-assisted chord-mode, and a redesigned UI optimized for live use.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Thu Dec 17 2026-1