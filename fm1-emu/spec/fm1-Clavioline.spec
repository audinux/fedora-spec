# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Clavioline.webp

Name: fm1-Clavioline
Version: 1.3
Release: 1%{?dist}
Summary: Turns the FM-1 into the 1947 Clavioline, an early electronic analog synthesizer. Faithfully rebuilt from the original circuit diagrams with distinctive tone-shaping stops, vibrato, knee-lever expression and vintage electronic sounds.
License: GPL-3.0
URL: https://github.com/MammothCheese/clavioline
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/clavioline-1.3.fwsc

%description
Turns the FM-1 into the 1947 Clavioline, an early electronic analog synthesizer. Faithfully rebuilt from the original circuit diagrams with distinctive tone-shaping stops, vibrato, knee-lever expression and vintage electronic sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3-1
- update to Wed Dec 30 2026-1