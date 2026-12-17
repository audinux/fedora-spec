# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-STRANGER_SYNTH.webp

Name: fm1-STRANGER_SYNTH
Version: 0.10.1
Release: 1%{?dist}
Summary: A performance synth in the spirit of the 80s analogue film scores: walls of detuned saws, arps on either hand following MIDI clock, chords from one finger, a sidechain, a heartbeat as the groove, eight tape and VHS performance effects, LINK to a second FM-1 with SIX MACHINES. A small town at night…
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/STRANGER_SYNTH
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/strangersynth-0.10.1.fwsc

%description
A performance synth in the spirit of the 80s analogue film scores: walls of detuned saws, arps on either hand following MIDI clock, chords from one finger, a sidechain, a heartbeat as the groove, eight tape and VHS performance effects, LINK to a second FM-1 with SIX MACHINES. A small town at night…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.10.1-1
- update to Thu Dec 17 2026-1