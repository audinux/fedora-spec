# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Bubba_Machine.webp

Name: fm1-Bubba_Machine
Version: 0.12.0
Release: 1.beta%{?dist}
Summary: A groovebox in the spirit of an MPC or a Maschine: six tracks, ten machines. Chop a sample into 16 pads, play 16 chords from the white keys, and sequence with chance, repeats and nudge on every step. Drums, 303, FM, wavetable, poly, strings, mallets and piano, each with its own screen.
License: GPL-3.0
URL: https://github.com/Erbubar23/bubba-machine
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bubba-0.12.0-beta.fwsc

%description
A groovebox in the spirit of an MPC or a Maschine: six tracks, ten machines. Chop a sample into 16 pads, play 16 chords from the white keys, and sequence with chance, repeats and nudge on every step. Drums, 303, FM, wavetable, poly, strings, mallets and piano, each with its own screen.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.12.0-1.beta
- update to Wed Dec 30 2026-1