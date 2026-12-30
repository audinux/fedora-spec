# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-NIMB-101.webp

Name: fm1-NIMB-101
Version: 0.1.3
Release: 1%{?dist}
Summary: Pocket-sized no-input mixing board: four channels, each with 4 effect slots (101 effects to choose from) and a 4x4 monitor matrix. No instruments. Endless feedback. Thousands of sonic combinations. Built for harsh noise and drone.
License: MPL-2.0
URL: https://github.com/Tower0fSilence/NIMB-101
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nimb101-0.1.3.fwsc

%description
Pocket-sized no-input mixing board: four channels, each with 4 effect slots (101 effects to choose from) and a 4x4 monitor matrix. No instruments. Endless feedback. Thousands of sonic combinations. Built for harsh noise and drone.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.3-1
- update to Wed Dec 30 2026-1