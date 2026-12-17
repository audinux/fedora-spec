# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-PULSAR.webp

Name: fm1-PULSAR
Version: 1.8.2
Release: 1.pz3%{?dist}
Summary: A drum machine for broken beats: real CC0 breaks, chopped and pitched to the tempo, two drum kits, 19 styles and 18 scenes from PULSAR's own generator, scenes A-D on the bar, an AUTO arrangement, 11 one-key tricks you can record, memory slots A-D, MIDI out and USB clock.
License: GPL-3.0
URL: https://github.com/drophlex/pulsar-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pulsar-1.8.2-pz3.fwsc

%description
A drum machine for broken beats: real CC0 breaks, chopped and pitched to the tempo, two drum kits, 19 styles and 18 scenes from PULSAR's own generator, scenes A-D on the bar, an AUTO arrangement, 11 one-key tricks you can record, memory slots A-D, MIDI out and USB clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.pz3
- update to Thu Dec 17 2026-1