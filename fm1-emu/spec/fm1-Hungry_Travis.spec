# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Hungry_Travis.webp

Name: fm1-Hungry_Travis
Version: 2026.11.10
Release: 1%{?dist}
Summary: A spoon-feeding balance game with a beatless ambient soundtrack and voiced reactions. Balance a bean, guide the spoon and try to feed Travis. Every fifth bite sets off a transformation.
License: GPL-3.0
URL: https://github.com/adamcharleswilsonmusic-code/Hungry-Travis
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hungrytravis-2026.11.10.fwsc

%description
A spoon-feeding balance game with a beatless ambient soundtrack and voiced reactions. Balance a bean, guide the spoon and try to feed Travis. Every fifth bite sets off a transformation.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2026.11.10-1
- update to Wed Dec 30 2026-1