# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Gravitone_Prism.webp

Name: fm1-Gravitone_Prism
Version: 1.0.2
Release: 1%{?dist}
Summary: Gravitone Prism is an original six-voice polyphonic synth. Three oscillators per voice, frequency and cross-modulation, a ten-slot modulation matrix, spatial and distortion effects, chord strum and arpeggiator. Open the cheat sheet for the Factory Patch Installer.
License: GPL-3.0
URL: https://github.com/roterodamus/Gravitone-Prism
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gravitoneprism-1.0.2.fwsc

%description
Gravitone Prism is an original six-voice polyphonic synth. Three oscillators per voice, frequency and cross-modulation, a ten-slot modulation matrix, spatial and distortion effects, chord strum and arpeggiator. Open the cheat sheet for the Factory Patch Installer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Thu Dec 31 2026-1