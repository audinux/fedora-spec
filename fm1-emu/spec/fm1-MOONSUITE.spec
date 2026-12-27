# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-MOONSUITE
Version: 2.3.0
Release: 1%{?dist}
Summary: 4-in-1 unified groovebox firmware for M-VAVE FM-1: MoonAcid (303 + Rave), MoonLoFi (Tape Chill), MoonDrum (11-track Drum), and MoonHop (Golden Era) with an animated 2x2 mascot launcher, hot-swap via HOME+GLO hold (500ms), and isolated persistent Flash partitions.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonsuite
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonsuite-2.3.0+8f446f59.fwsc

%description
4-in-1 unified groovebox firmware for M-VAVE FM-1: MoonAcid (303 + Rave), MoonLoFi (Tape Chill), MoonDrum (11-track Drum), and MoonHop (Golden Era) with an animated 2x2 mascot launcher, hot-swap via HOME+GLO hold (500ms), and isolated persistent Flash partitions.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 27 2026 Yann Collette <ycollette.nospam@free.fr> - 2.3.0-1
- update to Sun Dec 27 2026-1