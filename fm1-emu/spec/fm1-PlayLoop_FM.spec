# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-PlayLoop_FM.webp

Name: fm1-PlayLoop_FM
Version: 2.5.1
Release: 1%{?dist}
Summary: A drum machine with 4 tracks of 16 steps, 48 built-in sounds and a synth editor, 16 punch-in effects, an LFO page, a humanize and random pattern generator, patterns and song mode. Ported from the Playdate. USB audio and MIDI, MIDI clock sync (USB, MIDI IN jack, Pocket Operator/Volca), MIDI notes…
License: GPL-3.0
URL: https://github.com/PerplexOn/playloop-fm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/playloopfm-2.5.1.fwsc

%description
A drum machine with 4 tracks of 16 steps, 48 built-in sounds and a synth editor, 16 punch-in effects, an LFO page, a humanize and random pattern generator, patterns and song mode. Ported from the Playdate. USB audio and MIDI, MIDI clock sync (USB, MIDI IN jack, Pocket Operator/Volca), MIDI notes…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 2.5.1-1
- update to Thu Dec 17 2026-1