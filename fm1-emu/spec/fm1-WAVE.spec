# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-WAVE.webp

Name: fm1-WAVE
Version: 0.5.2
Release: 1%{?dist}
Summary: A wavetable groovebox: bass, pad, lead and wavetable drums, each sound with its own moving picture. Seven effects a track, a 16-step sequencer on the white keys, arp, scales and chords, LFO, a live page with mutes and beat repeats, 16 saves. A fork of SLOOP. Screen text in Spanish.
License: GPL-3.0
URL: https://github.com/kiframe/wave-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wave-0.5.2.fwsc

%description
A wavetable groovebox: bass, pad, lead and wavetable drums, each sound with its own moving picture. Seven effects a track, a 16-step sequencer on the white keys, arp, scales and chords, LFO, a live page with mutes and beat repeats, 16 saves. A fork of SLOOP. Screen text in Spanish.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.2-1
- update to Wed Dec 30 2026-1