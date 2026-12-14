# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Chimes
Version: 1.4.12-rc.1
Release: 1%{?dist}
Summary: Six tuned wind chimes for the M-VAVE FM-1. Play the tubes with keys or MIDI, let simulated gusts play them, and shape the tuning, wind, ring, echo and reverb.
License: GPL-3.0
URL: https://github.com/adamcharleswilsonmusic-code/chimes
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/chimes-1.4.12-rc.1.fwsc

%description
Six tuned wind chimes for the M-VAVE FM-1. Play the tubes with keys or MIDI, let simulated gusts play them, and shape the tuning, wind, ring, echo and reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.12-rc.1-1
- update to Mon Dec 14 2026-1