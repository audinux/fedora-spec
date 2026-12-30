# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tranquility_Bass.webp

Name: fm1-Tranquility_Bass
Version: 0.9
Release: 1%{?dist}
Summary: Born of a lifelong love for Apollo and the 80s hip hop I grew up on: a drum machine with breakbeat-style kits playing inside a generative space score. Real NASA transmissions on the upper keys, and a drone, pads, pulse and radio comms you bend with GRAVITY.
License: CC0-1.0
URL: https://github.com/smogdog/tranquilitybass
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tranquilitybass-0.9.fwsc

%description
Born of a lifelong love for Apollo and the 80s hip hop I grew up on: a drum machine with breakbeat-style kits playing inside a generative space score. Real NASA transmissions on the upper keys, and a drone, pads, pulse and radio comms you bend with GRAVITY.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Wed Dec 30 2026-1