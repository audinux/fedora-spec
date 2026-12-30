# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BrainVave_FM__and__Co._-_OFFWORLD.webp

Name: fm1-BrainVave_FM__and__Co._-_OFFWORLD
Version: 0.1.2
Release: 1.beta%{?dist}
Summary: Beta: OFFWORLD cinematic brass, night-city scenes, eight voices and MEMORY freeze meet BrainVave stereo beats, ocean noise, physical rain and wind, 29 automation lanes and carrier-following harmony.
License: MPL-2.0
URL: https://github.com/SonicAirPollution/BrainVave-FM-and-Co-OFFWORLD
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/brainvavefmcooffworld-0.1.2-beta.fwsc

%description
Beta: OFFWORLD cinematic brass, night-city scenes, eight voices and MEMORY freeze meet BrainVave stereo beats, ocean noise, physical rain and wind, 29 automation lanes and carrier-following harmony.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.2-1.beta
- update to Wed Dec 30 2026-1