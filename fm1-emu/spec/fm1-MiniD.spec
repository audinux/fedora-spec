# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MiniD.webp

Name: fm1-MiniD
Version: 0.9.2
Release: 1.beta%{?dist}
Summary: A three-oscillator subtractive synth for the M-VAVE FM-1. Shape sounds across six control pages, play 32 factory presets or save your own, and build patterns with a two-bar step sequencer, a latchable arpeggiator and oscillator chord mode.
License: GPL-3.0
URL: https://github.com/staxxsoftware/MiniD-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/minid-0.9.2-beta.fwsc

%description
A three-oscillator subtractive synth for the M-VAVE FM-1. Shape sounds across six control pages, play 32 factory presets or save your own, and build patterns with a two-bar step sequencer, a latchable arpeggiator and oscillator chord mode.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 0.9.2-1.beta
- update to Fri Jan 01 2027-1