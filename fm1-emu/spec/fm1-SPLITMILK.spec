# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SPLITMILK.webp

Name: fm1-SPLITMILK
Version: 1.0
Release: 1%{?dist}
Summary: SPLITMILK is a performance-focused firmware that separates the keyboard into two independent instruments, with chords, arpeggiators, effects and an adjustable split. Play both instruments live over built-in drum and pad sequencers to create music without endless menu-diving.
License: GPL-3.0
URL: https://github.com/MammothCheese/SPLITMILK
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/splitmilk-1.0.fwsc

%description
SPLITMILK is a performance-focused firmware that separates the keyboard into two independent instruments, with chords, arpeggiators, effects and an adjustable split. Play both instruments live over built-in drum and pad sequencers to create music without endless menu-diving.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1