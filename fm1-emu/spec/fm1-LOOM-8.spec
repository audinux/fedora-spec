# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LOOM-8.webp

Name: fm1-LOOM-8
Version: 0.46
Release: 1%{?dist}
Summary: A pocket groovebox inspired by the OP-XY: eight tracks on nine synths, three sample engines, a drum kit of eleven sounds, or MIDI out. A sequencer of up to 256 steps with tricks and locks, weave, a conductor for chords, throws, scenes and a song, and your own samples from the browser.
License: MPL-2.0
URL: https://github.com/charlesvestal/fm1-loom
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loom-0.46.fwsc

%description
A pocket groovebox inspired by the OP-XY: eight tracks on nine synths, three sample engines, a drum kit of eleven sounds, or MIDI out. A sequencer of up to 256 steps with tricks and locks, weave, a conductor for chords, throws, scenes and a song, and your own samples from the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.46-1
- update to Wed Dec 30 2026-1