# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Laboratory.webp

Name: fm1-Laboratory
Version: 1.0.7
Release: 1%{?dist}
Summary: An XY stereo scope, function generator, and two-channel oscilloscope for making and measuring sounds, exploring oscilloscope music from USB audio, and testing a growing roster of stereo effects.
License: MPL-2.0
URL: https://github.com/BridgeTech-Agent-Lab/foundation-laboratory
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/laboratory-1.0.7.fwsc

%description
An XY stereo scope, function generator, and two-channel oscilloscope for making and measuring sounds, exploring oscilloscope music from USB audio, and testing a growing roster of stereo effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.7-1
- update to Wed Dec 30 2026-1