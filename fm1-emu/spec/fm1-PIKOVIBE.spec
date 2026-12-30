# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PIKOVIBE.webp

Name: fm1-PIKOVIBE
Version: 4.2.1
Release: 1%{?dist}
Summary: A break machine you play with a ghost, after the Pikocore XL. Nine kits with grooves A to D and fills, 38 punch-in effects for any key with three settings each, a ghost that cuts and punches in time by dice you can keep, and a tape that grabs the last bars.
License: MIT
URL: https://github.com/ewlusky/pikovibe-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pikovibe-4.2.1.fwsc

%description
A break machine you play with a ghost, after the Pikocore XL. Nine kits with grooves A to D and fills, 38 punch-in effects for any key with three settings each, a ghost that cuts and punches in time by dice you can keep, and a tape that grabs the last bars.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 4.2.1-1
- update to Wed Dec 30 2026-1