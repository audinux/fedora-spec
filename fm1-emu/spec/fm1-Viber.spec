# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Viber.webp

Name: fm1-Viber
Version: 1.2
Release: 1%{?dist}
Summary: Six-track groovebox for the FM-1: synths and drums, a wavetable engine, clips on two pages, Ableton-style knobs and a master VU meter. Based on Skiff and Felucca.
License: GPL-3.0
URL: https://github.com/ant25fr/viber
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/viber-1.2+0060a196.fwsc

%description
Six-track groovebox for the FM-1: synths and drums, a wavetable engine, clips on two pages, Ableton-style knobs and a master VU meter. Based on Skiff and Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2-1
- update to Wed Dec 30 2026-1