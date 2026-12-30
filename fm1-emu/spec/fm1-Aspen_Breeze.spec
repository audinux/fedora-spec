# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Aspen_Breeze.webp

Name: fm1-Aspen_Breeze
Version: 0.9.12
Release: 1%{?dist}
Summary: A generative ambient instrument for the M-VAVE FM-1. Four independent organisms - Pad, Bells, Bass and Pulse - follow a chord and scale, listen to each other through a Matrix, and send events to a shared Event Engine. A drone and tape-like echo broaden the landscape.
License: MPL-2.0
URL: https://github.com/SalteeDog/mvave-fm1-garden
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aspenbreeze-0.9.12.fwsc

%description
A generative ambient instrument for the M-VAVE FM-1. Four independent organisms - Pad, Bells, Bass and Pulse - follow a chord and scale, listen to each other through a Matrix, and send events to a shared Event Engine. A drone and tape-like echo broaden the landscape.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.12-1
- update to Wed Dec 30 2026-1