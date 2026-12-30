# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BrainVave_FM__and__Co._-_Felucca.webp

Name: fm1-BrainVave_FM__and__Co._-_Felucca
Version: 1.5
Release: 1.beta%{?dist}
Summary: Beta: Felucca four-track synthesis meets BrainVave stereo beat oscillators, ocean noise, physical rain and wind, 29 automation lanes, harmonic pull and animated graphics. First BrainVave FM & Co. integration. Read the README before switching firmware.
License: GPL-3.0
URL: https://github.com/SonicAirPollution/BrainVave-FM-and-Co-Felucca
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/brainvavefmcofelucca-1.5-beta.fwsc

%description
Beta: Felucca four-track synthesis meets BrainVave stereo beat oscillators, ocean noise, physical rain and wind, 29 automation lanes, harmonic pull and animated graphics. First BrainVave FM & Co. integration. Read the README before switching firmware.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5-1.beta
- update to Wed Dec 30 2026-1