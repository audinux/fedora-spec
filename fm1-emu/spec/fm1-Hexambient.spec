# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Hexambient.webp

Name: fm1-Hexambient
Version: 0.071
Release: 1%{?dist}
Summary: Up to six points wander over a honeycomb of 12 by 6 cells and play it. Each row is an instrument, each cell a note, each point has its own chances. One knob leads from a strict sequence to chaos and home again. 72 sounds, 12 presets, 24 places, arpeggiator, and keys to play along.
License: MIT
URL: https://github.com/ascorbin/hexambient
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hexambient-0.071.fwsc

%description
Up to six points wander over a honeycomb of 12 by 6 cells and play it. Each row is an instrument, each cell a note, each point has its own chances. One knob leads from a strict sequence to chaos and home again. 72 sounds, 12 presets, 24 places, arpeggiator, and keys to play along.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.071-1
- update to Wed Dec 30 2026-1