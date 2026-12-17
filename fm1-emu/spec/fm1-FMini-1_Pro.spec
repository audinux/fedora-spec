# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-FMini-1_Pro.webp

Name: fm1-FMini-1_Pro
Version: 1.0.3
Release: 1%{?dist}
Summary: An emulation of the classic Minimoog Model D for the M-VAVE FM-1, with onboard effects, arpeggiator, step sequencer, chord mode, USB MIDI host and Bluetooth LE MIDI.
License: GPL-3.0
URL: https://github.com/glamcoder/fmini-1-pro/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmini1pro-1.0.3.fwsc

%description
An emulation of the classic Minimoog Model D for the M-VAVE FM-1, with onboard effects, arpeggiator, step sequencer, chord mode, USB MIDI host and Bluetooth LE MIDI.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Thu Dec 17 2026-1