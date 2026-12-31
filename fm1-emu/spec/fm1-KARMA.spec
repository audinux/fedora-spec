# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KARMA.webp

Name: fm1-KARMA
Version: 3.2.1
Release: 1%{?dist}
Summary: A four-track groovebox: acid bass, Juno-style poly, physical modelling, two dozen synthesis models and a drum synth. Record into it over USB or Bluetooth, slice it, or sing through the vocoder. A 64-step sequencer with song mode, generators that write parts, Bluetooth MIDI and stems over USB.
License: GPL-3.0
URL: https://github.com/eatyourgreensstudio-dotcom/karma-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/karma-3.2.1.fwsc

%description
A four-track groovebox: acid bass, Juno-style poly, physical modelling, two dozen synthesis models and a drum synth. Record into it over USB or Bluetooth, slice it, or sing through the vocoder. A 64-step sequencer with song mode, generators that write parts, Bluetooth MIDI and stems over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 3.2.1-1
- update to Thu Dec 31 2026-1