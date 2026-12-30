# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TOMBA-1.webp

Name: fm1-TOMBA-1
Version: 1.3.3
Release: 1%{?dist}
Summary: A deep drone that evolves. Press a key and the drone starts in that key; press another and it moves there slowly, the shared notes staying. EVOLVE keeps every part drifting and SPEED sets how fast, inside a long bright room, a ping-pong echo and a soft pulse.
License: MPL-2.0
URL: https://github.com/pour-over/tomba-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tomba1-1.3.3.fwsc

%description
A deep drone that evolves. Press a key and the drone starts in that key; press another and it moves there slowly, the shared notes staying. EVOLVE keeps every part drifting and SPEED sets how fast, inside a long bright room, a ping-pong echo and a soft pulse.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.3.3-1
- update to Wed Dec 30 2026-1