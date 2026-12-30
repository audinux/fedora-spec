# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OM-1.webp

Name: fm1-OM-1
Version: 0.071
Release: 1%{?dist}
Summary: Jake Handy's h1, taken further. New in OM-1: ACID, a resonant bass drawn as a spinning lemon, ORIG with nine FM voices, eight slots for whole songs, loop and steps playing together, and key velocity (from CTL-1). Fifteen of h1's animated instruments are here, too.
License: MIT
URL: https://github.com/ascorbin/om-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/om1-0.071.fwsc

%description
Jake Handy's h1, taken further. New in OM-1: ACID, a resonant bass drawn as a spinning lemon, ORIG with nine FM voices, eight slots for whole songs, loop and steps playing together, and key velocity (from CTL-1). Fifteen of h1's animated instruments are here, too.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.071-1
- update to Wed Dec 30 2026-1