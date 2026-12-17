# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-LOAF_BREAKER.webp

Name: fm1-LOAF_BREAKER
Version: 0.9.136
Release: 1%{?dist}
Summary: A hardcore kick synthesizer powerhouse (gabber, terror, speedcore) and a breakbeat and loop chopper (based on CHOPPAH): twenty kicks with distortion, sliced breaks and your own loops, effects, drums, songs with drops, a BEGINNER mode, a VST. On the LOAF BREAKER site: 90+ breaks, any loop of yours.
License: MPL-2.0
URL: https://github.com/FLEXOR-R/loaf-breaker
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loafbreaker-0.9.136.fwsc

%description
A hardcore kick synthesizer powerhouse (gabber, terror, speedcore) and a breakbeat and loop chopper (based on CHOPPAH): twenty kicks with distortion, sliced breaks and your own loops, effects, drums, songs with drops, a BEGINNER mode, a VST. On the LOAF BREAKER site: 90+ breaks, any loop of yours.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.136-1
- update to Thu Dec 17 2026-1