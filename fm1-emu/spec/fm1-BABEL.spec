# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BABEL.webp

Name: fm1-BABEL
Version: 1.0.1
Release: 1%{?dist}
Summary: An ambient instrument that evolves like a language: four voices, one per humour, teach each other their words. Play the piano on the keys and steer the balance of the humours with the four knobs.
License: GPL-3.0
URL: https://github.com/alb-bis/Babel
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/babel-1.0.1+f68f216c.fwsc

%description
An ambient instrument that evolves like a language: four voices, one per humour, teach each other their words. Play the piano on the keys and steer the balance of the humours with the four knobs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1