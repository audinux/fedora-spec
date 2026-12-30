# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MIDI_Moth.webp

Name: fm1-MIDI_Moth
Version: 0.1
Release: 1%{?dist}
Summary: Turns the FM-1 into an effects box for your sequence: random drops, stutters, in-key harmony, speed changes, grains and chaos, moved by 8 LFOs up to 512 beats long. Or fly a moth to play them. Notes come in on the MIDI jack, leave over USB; needs a computer.
License: MPL-2.0
URL: https://github.com/MFRuggs/midi-moth
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/midimoth-0.1.fwsc

%description
Turns the FM-1 into an effects box for your sequence: random drops, stutters, in-key harmony, speed changes, grains and chaos, moved by 8 LFOs up to 512 beats long. Or fly a moth to play them. Notes come in on the MIDI jack, leave over USB; needs a computer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1