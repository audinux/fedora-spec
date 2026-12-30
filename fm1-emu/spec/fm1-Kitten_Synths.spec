# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Kitten_Synths.webp

Name: fm1-Kitten_Synths
Version: 2.8
Release: 1.kitten.15%{?dist}
Summary: A SLOOP 2.8 groovebox with six tracks playing at once: four synths and two drum kits. 64-step sequencer, song mode, punch-in FX and MIDI over USB and TRS. Records over USB as an 8-channel audio interface (the master plus each track separately), no drivers needed. Includes MUUG, a Minimoog-style…
License: GPL-3.0
URL: https://github.com/BlackKittenDevices/Kitten-Synths
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/kitten-2.8-kitten.15.fwsc

%description
A SLOOP 2.8 groovebox with six tracks playing at once: four synths and two drum kits. 64-step sequencer, song mode, punch-in FX and MIDI over USB and TRS. Records over USB as an 8-channel audio interface (the master plus each track separately), no drivers needed. Includes MUUG, a Minimoog-style…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.8-1.kitten.15
- update to Wed Dec 30 2026-1