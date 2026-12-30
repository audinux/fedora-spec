# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Quartet.webp

Name: fm1-Quartet
Version: 3.2
Release: 1%{?dist}
Summary: A pedal-driven groovebox for musicians: lead, pads, bass and drums, each through its own board of 30 effect pedals. 72 sounds, 23 kits, step and live recording, and a song sequencer.
License: GPL-3.0
URL: https://github.com/MammothCheese/quartet
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/quartet-3.2.fwsc

%description
A pedal-driven groovebox for musicians: lead, pads, bass and drums, each through its own board of 30 effect pedals. 72 sounds, 23 kits, step and live recording, and a song sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.2-1
- update to Wed Dec 30 2026-1