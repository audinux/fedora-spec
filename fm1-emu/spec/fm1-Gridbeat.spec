# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Gridbeat.webp

Name: fm1-Gridbeat
Version: 0.1.0
Release: 1%{?dist}
Summary: Drums, bass and drones you play as pictures. Sixteen-step 808 and 909 style drum machines, a looper with layers, and ready-made bases to play over. h1's interface by Jake Handy, with our own instruments.
License: MIT
URL: https://github.com/vespassassina/gridbeat
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gridbeat-0.1.0.fwsc

%description
Drums, bass and drones you play as pictures. Sixteen-step 808 and 909 style drum machines, a looper with layers, and ready-made bases to play over. h1's interface by Jake Handy, with our own instruments.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1
- update to Wed Dec 30 2026-1