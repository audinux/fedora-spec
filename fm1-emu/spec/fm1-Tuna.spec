# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tuna.webp

Name: fm1-Tuna
Version: 1.4.1
Release: 1.4dec01b%{?dist}
Summary: Generative music for the FM-1: it composes as it plays, melody, bass, accompaniment and percussion shaped by music theory out of controlled randomness. Pick a composer or one of 86 genres across eight decades and it plays in that manner, endlessly and never twice the same.
License: GPL-3.0
URL: https://github.com/delirioux/tuna
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tuna-1.4.1-4dec01b.fwsc

%description
Generative music for the FM-1: it composes as it plays, melody, bass, accompaniment and percussion shaped by music theory out of controlled randomness. Pick a composer or one of 86 genres across eight decades and it plays in that manner, endlessly and never twice the same.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.1-1.4dec01b
- update to Wed Dec 30 2026-1