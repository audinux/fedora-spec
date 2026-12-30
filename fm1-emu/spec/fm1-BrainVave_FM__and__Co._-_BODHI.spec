# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BrainVave_FM__and__Co._-_BODHI.webp

Name: fm1-BrainVave_FM__and__Co._-_BODHI
Version: 0.1
Release: 1.beta%{?dist}
Summary: Beta: BODHI formant singer, chanting drone and ritual percussion meet BrainVave dry stereo beat, ocean noise, rain, wind and 29 automation lanes. Carrier-following harmony and beat-guided breathing. Read the guide before flashing.
License: GPL-3.0
URL: https://github.com/SonicAirPollution/BrainVave-FM-and-Co-BODHI
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/brainvavefmcobodhi-0.1-beta.fwsc

%description
Beta: BODHI formant singer, chanting drone and ritual percussion meet BrainVave dry stereo beat, ocean noise, rain, wind and 29 automation lanes. Carrier-following harmony and beat-guided breathing. Read the guide before flashing.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1.beta
- update to Wed Dec 30 2026-1