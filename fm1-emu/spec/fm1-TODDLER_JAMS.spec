# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TODDLER_JAMS.webp

Name: fm1-TODDLER_JAMS
Version: 0.1
Release: 1%{?dist}
Summary: A music toy for very small hands. Sixteen animal friends who pop up and say their sounds, a rainbow xylophone with smiling shapes, a silly blob with boings and honks; a band to jam with, sing-alongs, bubbles and peekaboo. No menus, nothing flashes, and a volume ceiling for grown-ups.
License: GPL-3.0
URL: https://github.com/PonkFM/toddler-jams
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/toddlerjams-0.1.fwsc

%description
A music toy for very small hands. Sixteen animal friends who pop up and say their sounds, a rainbow xylophone with smiling shapes, a silly blob with boings and honks; a band to jam with, sing-alongs, bubbles and peekaboo. No menus, nothing flashes, and a volume ceiling for grown-ups.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1