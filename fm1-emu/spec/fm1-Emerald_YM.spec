# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Emerald_YM.webp

Name: fm1-Emerald_YM
Version: 1.0.12
Release: 1%{?dist}
Summary: Generative 16-bit music for FM-1: five YM2612 FM voices, DAC drums and Sega-style PSG. Play live keys over an evolving backing, with saved levels, decay, color and echo for twelve instruments.
License: GPL-3.0
URL: https://github.com/caspiuslabs/emerald-ym
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/emeraldym-1.0.12.fwsc

%description
Generative 16-bit music for FM-1: five YM2612 FM voices, DAC drums and Sega-style PSG. Play live keys over an evolving backing, with saved levels, decay, color and echo for twelve instruments.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.12-1
- update to Wed Dec 30 2026-1