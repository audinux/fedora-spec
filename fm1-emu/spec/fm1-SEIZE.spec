# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEIZE.webp

Name: fm1-SEIZE
Version: 0.2.6
Release: 1%{?dist}
Summary: A 16-track MIDI sequencer that shows the whole song on one screen: up to 12,000 notes, a synthesiser on every track, 79 sounds, 34 drum kits, a mixer, undo, MIDI in and out on 16 channels. Record a voice and the tracks you choose sing its words. Its web page (EDITOR) turns MIDI files into songs.
License: GPL-3.0
URL: https://github.com/svlachos91-max/SEIZE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seize-0.2.6.fwsc

%description
A 16-track MIDI sequencer that shows the whole song on one screen: up to 12,000 notes, a synthesiser on every track, 79 sounds, 34 drum kits, a mixer, undo, MIDI in and out on 16 channels. Record a voice and the tracks you choose sing its words. Its web page (EDITOR) turns MIDI files into songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.6-1
- update to Wed Dec 30 2026-1