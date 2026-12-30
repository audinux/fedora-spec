# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BRUSSELS.webp

Name: fm1-BRUSSELS
Version: 0.9.3
Release: 1%{?dist}
Summary: A soft, light-filled Brussels groovebox for the M-VAVE FM-1: six tracks, animated creatures, warm custom sounds and gentle hold shortcuts, made for quiet sketches and joyful live moments.
License: GPL-3.0
URL: https://github.com/fadyOne/brussels-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/brussels-0.9.3.fwsc

%description
A soft, light-filled Brussels groovebox for the M-VAVE FM-1: six tracks, animated creatures, warm custom sounds and gentle hold shortcuts, made for quiet sketches and joyful live moments.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.3-1
- update to Wed Dec 30 2026-1