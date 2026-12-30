# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-AFTAB__The_SUN_.webp

Name: fm1-AFTAB__The_SUN_
Version: 1.8.4
Release: 1%{?dist}
Summary: A groovebox for the FM-1 in the spirit of the Roland S-1: a synth with 2 to 7 voice unison, a bass lane, a 4-operator FM lane or a harmonic drone, 11 synthesised drums, a piano roll sequencer, arpeggiator and effects, live mutes and FX on the lanes page, with a 32-slot FM library.
License: GPL-3.0
URL: https://github.com/saeen007/AFTAB
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/aftabthesun-1.8.4.fwsc

%description
A groovebox for the FM-1 in the spirit of the Roland S-1: a synth with 2 to 7 voice unison, a bass lane, a 4-operator FM lane or a harmonic drone, 11 synthesised drums, a piano roll sequencer, arpeggiator and effects, live mutes and FX on the lanes page, with a 32-slot FM library.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.4-1
- update to Wed Dec 30 2026-1