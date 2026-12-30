# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Gravitone_Prism.webp

Name: fm1-Gravitone_Prism
Version: 1.0.1
Release: 1%{?dist}
Summary: Play a polyphonic synth with three oscillators, MPE, chord strumming and an arpeggiator. Shape sounds with a ten-slot modulation matrix, explore 66 original presets or edit patches in your browser.
License: GPL-3.0
URL: https://github.com/roterodamus/Gravitone-Prism
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gravitoneprism-1.0.1.fwsc

%description
Play a polyphonic synth with three oscillators, MPE, chord strumming and an arpeggiator. Shape sounds with a ten-slot modulation matrix, explore 66 original presets or edit patches in your browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1