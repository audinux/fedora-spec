# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OpenVALive.webp

Name: fm1-OpenVALive
Version: 0.3.7
Release: 1%{?dist}
Summary: A live-first instrument: four synth and drum tracks with their own loops, recorded bar line to bar line (LOOP REC, GRAB, PUNCH, overdub), motion lanes for the knobs, undo, scenes and Morph, hold-to-play effects, and a Creative Engine that mutates, humanizes, fills or simplifies what you played. A…
License: MIT
URL: https://github.com/Tom-Rfid/OpenVALive_FM-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/openvalive-0.3.7.fwsc

%description
A live-first instrument: four synth and drum tracks with their own loops, recorded bar line to bar line (LOOP REC, GRAB, PUNCH, overdub), motion lanes for the knobs, undo, scenes and Morph, hold-to-play effects, and a Creative Engine that mutates, humanizes, fills or simplifies what you played. A…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.7-1
- update to Wed Dec 30 2026-1