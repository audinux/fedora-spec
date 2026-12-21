# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-JT-80x0.webp

Name: fm1-JT-80x0
Version: 4.4.1
Release: 1%{?dist}
Summary: A JP-8000/8080-style virtual analog on twelve voices: the JT-8000 engine ported to the FM-1, with Super Saw, the JP filter, multi-effects, delay, a plate reverb, an arpeggiator and 64 programs, every knob on the JP-8080's own MIDI CCs.
License: GPL-3.0
URL: https://github.com/bk40-home/M-vance
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mvance-4.4.1.fwsc

%description
A JP-8000/8080-style virtual analog on twelve voices: the JT-8000 engine ported to the FM-1, with Super Saw, the JP filter, multi-effects, delay, a plate reverb, an arpeggiator and 64 programs, every knob on the JP-8080's own MIDI CCs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 4.4.1-1
- update to Mon Dec 21 2026-1