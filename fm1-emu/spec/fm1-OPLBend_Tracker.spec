# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OPLBend_Tracker.webp

Name: fm1-OPLBend_Tracker
Version: 0.4.1
Release: 1%{?dist}
Summary: An LSDJ-style tracker on an OPL3-style FM engine, with 2,103 presets. The keyboard doubles as a gamepad to write songs fast, with FX inspired by circuit bending, a drum machine and a looper. Songs open and export as AdLib Tracker II .A2M files.
License: GPL-3.0
URL: https://github.com/AudrenThibault/OPLBend-Tracker
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/oplbendtracker-0.4.1.fwsc

%description
An LSDJ-style tracker on an OPL3-style FM engine, with 2,103 presets. The keyboard doubles as a gamepad to write songs fast, with FX inspired by circuit bending, a drum machine and a looper. Songs open and export as AdLib Tracker II .A2M files.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.1-1
- update to Wed Dec 30 2026-1