# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BIG_SCREEN_CLASSICAL.webp

Name: fm1-BIG_SCREEN_CLASSICAL
Version: 1.2.1
Release: 1%{?dist}
Summary: Classical music on the FM-1: real recorded piano, harpsichord, organ, strings, violin, cello, harp, flute, horn, choir and bells; seven historical tunings, concert pitch 415 to 466, rooms up to a cathedral, Double to Quadruple tracking, and eight classics to hear or learn with the key lights.
License: MIT
URL: https://github.com/pfkellogg/fm1-classical
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bigscreenclassical-1.2.1.fwsc

%description
Classical music on the FM-1: real recorded piano, harpsichord, organ, strings, violin, cello, harp, flute, horn, choir and bells; seven historical tunings, concert pitch 415 to 466, rooms up to a cathedral, Double to Quadruple tracking, and eight classics to hear or learn with the key lights.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1
- update to Wed Dec 30 2026-1