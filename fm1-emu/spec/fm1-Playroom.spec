# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Playroom.webp

Name: fm1-Playroom
Version: 1.0.0
Release: 1%{?dist}
Summary: A kid-friendly toy box with paper cut-out art: 16 animals, 12 instruments, 8 drum kits, 9 vehicles and 6 sea creatures. Every key makes the character bounce and sing, PLAY sings 12 public-domain songs while key lights teach the tune, and nothing can be saved or broken.
License: MIT
URL: https://github.com/BrianGreenbaum/fm-1-playroom
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/playroom-1.0.0.fwsc

%description
A kid-friendly toy box with paper cut-out art: 16 animals, 12 instruments, 8 drum kits, 9 vehicles and 6 sea creatures. Every key makes the character bounce and sing, PLAY sings 12 public-domain songs while key lights teach the tune, and nothing can be saved or broken.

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