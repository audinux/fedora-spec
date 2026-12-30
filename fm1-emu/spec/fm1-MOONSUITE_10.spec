# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOONSUITE_10.webp

Name: fm1-MOONSUITE_10
Version: 2.1.0
Release: 1%{?dist}
Summary: MOONSUITE 10-IN-1 Ultimate Firmware for M-VAVE FM-1 (FM-1_744) uniting ALL 10 approved engines (Techno, House, DnB, Ambient, Acid, Hop, Trap, Dub, Wave, Chip) in one animated 2x5 launcher with isolated Flash saves!
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonsuite10
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonsuite10-2.1.0.fwsc

%description
MOONSUITE 10-IN-1 Ultimate Firmware for M-VAVE FM-1 (FM-1_744) uniting ALL 10 approved engines (Techno, House, DnB, Ambient, Acid, Hop, Trap, Dub, Wave, Chip) in one animated 2x5 launcher with isolated Flash saves!

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.1.0-1
- update to Wed Dec 30 2026-1