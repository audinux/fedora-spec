# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SiDJ.webp

Name: fm1-SiDJ
Version: 1.7.0
Release: 1%{?dist}
Summary: Plays C64 SID music from HVSC on one or two emulated SIDs (6581 or 8580) and remixes every voice live: transpose, mute, solo, swap waveforms, bend envelopes and filter, LFOs, tempo. Out of the jack, as USB audio, to a Bluetooth speaker or over ASID to a real SID. Sends or follows MIDI clock.
License: GPL-3.0
URL: https://github.com/thomasj/fm1-sidj
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sidj-1.7.0.fwsc

%description
Plays C64 SID music from HVSC on one or two emulated SIDs (6581 or 8580) and remixes every voice live: transpose, mute, solo, swap waveforms, bend envelopes and filter, LFOs, tempo. Out of the jack, as USB audio, to a Bluetooth speaker or over ASID to a real SID. Sends or follows MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.0-1
- update to Wed Dec 30 2026-1