# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ARP_WAV_09.webp

Name: fm1-ARP_WAV_09
Version: 1.0.9
Release: 1%{?dist}
Summary: 0902 is a minimalist and instinctive FirmWare. A lead Arp, few drone Bass notes, a 80's Drum kit, and a Fm radio. Don’t rack your brain over functions, menus, submenus, presets. Experiment and turn the knobs !
License: GPL-3.0
URL: https://github.com/wav0902/wav-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/arpwav09-1.0.9.fwsc

%description
0902 is a minimalist and instinctive FirmWare. A lead Arp, few drone Bass notes, a 80's Drum kit, and a Fm radio. Don’t rack your brain over functions, menus, submenus, presets. Experiment and turn the knobs !

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.9-1
- update to Wed Dec 30 2026-1