# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FLAT-20.webp

Name: fm1-FLAT-20
Version: 0.8.0
Release: 1%{?dist}
Summary: A circuit-level model of the Korg MS-20, built from its service manual's part values: KORG35 filters solved sample by sample, the transistor VCA, RC envelopes and a patch panel wired as real circuits. A companion macOS app shows the whole front panel live and patches cables by mouse.
License: GPL-3.0
URL: https://github.com/thenewwazoo/FLAT-20
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/flat20-0.8.0.fwsc

%description
A circuit-level model of the Korg MS-20, built from its service manual's part values: KORG35 filters solved sample by sample, the transistor VCA, RC envelopes and a patch panel wired as real circuits. A companion macOS app shows the whole front panel live and patches cables by mouse.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.0-1
- update to Wed Dec 30 2026-1