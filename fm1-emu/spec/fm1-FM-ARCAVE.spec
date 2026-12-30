# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM-ARCAVE.webp

Name: fm1-FM-ARCAVE
Version: 0.34
Release: 1%{?dist}
Summary: Open beta indie game for the FM-1. Lots of love and many hours of human play testing have gone into it. The intro is about 5 min, then it's open play. Load your FM-1's save to the browser over Bluetooth and play wirelessly in Big Screen mode. Swap games and instruments on the GitHub Machines page.
License: GPL-3.0
URL: https://github.com/mystic-arcave/FM-Arcave
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmarcave-0.34.fwsc

%description
Open beta indie game for the FM-1. Lots of love and many hours of human play testing have gone into it. The intro is about 5 min, then it's open play. Load your FM-1's save to the browser over Bluetooth and play wirelessly in Big Screen mode. Swap games and instruments on the GitHub Machines page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.34-1
- update to Wed Dec 30 2026-1