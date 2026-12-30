# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Turbo_Guys.webp

Name: fm1-Turbo_Guys
Version: 1.0.0
Release: 1%{?dist}
Summary: Turn the FM-1 into a pocket garage: 23 engine profiles, cold starts, revving, automatic and manual driving, exhaust crackles, turbo upgrades, simulated dyno and records. Fully offline.
License: MPL-2.0
URL: https://github.com/Modwavelabs/turbo-guys
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/turboguys-1.0.0.fwsc

%description
Turn the FM-1 into a pocket garage: 23 engine profiles, cold starts, revving, automatic and manual driving, exhaust crackles, turbo upgrades, simulated dyno and records. Fully offline.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1