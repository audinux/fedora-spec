# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GM-1.webp

Name: fm1-GM-1
Version: 0.6.1
Release: 1%{?dist}
Summary: Turns the FM-1 into a General MIDI sound module: MIDI over USB, Bluetooth LE or TRS plays the 128 GM instruments and the drum kit on 16 channels, with 24 voices and a dot-matrix LCD showing every track.
License: GPL-3.0
URL: https://github.com/Bat51/gm-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gm1-0.6.1.fwsc

%description
Turns the FM-1 into a General MIDI sound module: MIDI over USB, Bluetooth LE or TRS plays the 128 GM instruments and the drum kit on 16 channels, with 24 voices and a dot-matrix LCD showing every track.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.1-1
- update to Wed Dec 30 2026-1