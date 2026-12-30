# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MOON_STREET.webp

Name: fm1-MOON_STREET
Version: 2.1.0
Release: 1%{?dist}
Summary: MOON STREET (4-in-1) firmware for M-VAVE FM-1 (FM-1_742): MoonTrap, MoonHop, MoonDub & MoonAmbient with DX7 FM synthesis, 27-key CHOP remix, and isolated NOR Flash saves.
License: GPL-3.0
URL: https://github.com/guilhermeprimata/moonstreet
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/moonstreet-2.1.0.fwsc

%description
MOON STREET (4-in-1) firmware for M-VAVE FM-1 (FM-1_742): MoonTrap, MoonHop, MoonDub & MoonAmbient with DX7 FM synthesis, 27-key CHOP remix, and isolated NOR Flash saves.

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