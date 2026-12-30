# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ZENITH-1.webp

Name: fm1-ZENITH-1
Version: 1.0
Release: 1%{?dist}
Summary: Generative ambient that plays itself, and you can steer it: swap the sounds of the pads, bells, bass, beats, lead and air, guide where it goes, or let it wander through 8 worlds. 27 melodic effects, strum or play the lead on the keys. Works on older and newer FM-1s.
License: MPL-2.0
URL: https://github.com/sparky480v/zenith-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/zenith1-1.0.fwsc

%description
Generative ambient that plays itself, and you can steer it: swap the sounds of the pads, bells, bass, beats, lead and air, guide where it goes, or let it wander through 8 worlds. 27 melodic effects, strum or play the lead on the keys. Works on older and newer FM-1s.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1