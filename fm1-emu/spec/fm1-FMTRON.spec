# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMTRON.webp

Name: fm1-FMTRON
Version: 1.9.54
Release: 1%{?dist}
Summary: Mellotron-style tape groovebox for FM-1: 3 tape tracks + drums, 12 CC0 instruments on device (78 in editor, plus your WAVs), Sloop sequencer, tape SAT/WOW/FLUT/WEAR and MIDI performance controls.
License: GPL-3.0
URL: https://github.com/Tower0fSilence/FMtron
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmtron-1.9.54.fwsc

%description
Mellotron-style tape groovebox for FM-1: 3 tape tracks + drums, 12 CC0 instruments on device (78 in editor, plus your WAVs), Sloop sequencer, tape SAT/WOW/FLUT/WEAR and MIDI performance controls.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9.54-1
- update to Wed Dec 30 2026-1