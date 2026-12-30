# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ANDROMEDA.webp

Name: fm1-ANDROMEDA
Version: 1.8.2
Release: 1.an4.r10%{?dist}
Summary: A generative ambient synth with four tracks of pads, bells, bass and soft beats. Choose from 13 moods, create evolving music that stays in key, and play along through tape echo. Explore 60 sounds arranged as a star map.
License: GPL-3.0
URL: https://github.com/drophlex/ANDROMEDAFM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/andromeda-1.8.2-an4-r10.fwsc

%description
A generative ambient synth with four tracks of pads, bells, bass and soft beats. Choose from 13 moods, create evolving music that stays in key, and play along through tape echo. Explore 60 sounds arranged as a star map.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.an4.r10
- update to Wed Dec 30 2026-1