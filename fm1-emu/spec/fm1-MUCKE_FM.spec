# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MUCKE_FM.webp

Name: fm1-MUCKE_FM
Version: 0.9.0
Release: 1%{?dist}
Summary: Five classics rebuilt, nothing sampled: two basses, percussion, a drum kit, a 70s string machine. Song Dice rolls whole songs, live mode plays them. Keeps your FM-1's original bootloader. The hub installs the firmware only: our own installer (see the README) adds the five instruments and songs.
License: MPL-2.0
URL: https://github.com/marcvannuffel/MuckeFM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/muckefm-0.9.0.fwsc

%description
Five classics rebuilt, nothing sampled: two basses, percussion, a drum kit, a 70s string machine. Song Dice rolls whole songs, live mode plays them. Keeps your FM-1's original bootloader. The hub installs the firmware only: our own installer (see the README) adds the five instruments and songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.0-1
- update to Wed Dec 30 2026-1