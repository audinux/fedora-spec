# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-FiendBOX.webp

Name: fm1-FiendBOX
Version: 0.9
Release: 1%{?dist}
Summary: Demon synth firmware for the M-VAVE FM-1: JRPG dungeon scenes, animated familiars, coven & SCRYING crystal orb visualizers, bytebeat/floatbeat synthesis, DRUM-X 8-voice synthesized drums, hall reverb, tape/crush, and hurdy-gurdy.
License: GPL-3.0
URL: https://github.com/emilystgeist/fiendbox
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fiendbox-0.9.fwsc

%description
Demon synth firmware for the M-VAVE FM-1: JRPG dungeon scenes, animated familiars, coven & SCRYING crystal orb visualizers, bytebeat/floatbeat synthesis, DRUM-X 8-voice synthesized drums, hall reverb, tape/crush, and hurdy-gurdy.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Thu Dec 17 2026-1