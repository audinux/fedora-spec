# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MBV-1.webp

Name: fm1-MBV-1
Version: 1.0.2
Release: 1%{?dist}
Summary: A six-track shoegaze groovebox for the FM-1. Record a loop, double a part and change the ending. Queue scenes or switch songs on the next bar. Run glide guitar through reverse reverb and fuzz, or start with 32 editable songs, 256 sounds, 36 kits and 200 beats.
License: GPL-3.0
URL: https://github.com/krachmaninoff/MBV-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mbv1-1.0.2.fwsc

%description
A six-track shoegaze groovebox for the FM-1. Record a loop, double a part and change the ending. Queue scenes or switch songs on the next bar. Run glide guitar through reverse reverb and fuzz, or start with 32 editable songs, 256 sounds, 36 kits and 200 beats.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1