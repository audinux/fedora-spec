# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-LOAF_BREAKER
Version: 0.9.130
Release: 1%{?dist}
Summary: A hardcore kick synthesizer powerhouse (gabber, terror, speedcore) and a breakbeat chopper (based on CHOPPAH): twenty kicks with distortion, sliced breaks, effects, drums, songs with drops, a BEGINNER mode, a VST. All the tools are on the LOAF BREAKER site; its editor adds 5 to 7 breaks from 90+.
License: MPL-2.0
URL: https://github.com/FLEXOR-R/loaf-breaker
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loafbreaker-0.9.130.fwsc

%description
A hardcore kick synthesizer powerhouse (gabber, terror, speedcore) and a breakbeat chopper (based on CHOPPAH): twenty kicks with distortion, sliced breaks, effects, drums, songs with drops, a BEGINNER mode, a VST. All the tools are on the LOAF BREAKER site; its editor adds 5 to 7 breaks from 90+.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.130-1
- update to Mon Dec 14 2026-1