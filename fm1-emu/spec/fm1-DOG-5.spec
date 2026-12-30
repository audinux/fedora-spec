# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-DOG-5.png

Name: fm1-DOG-5
Version: 0.5.1
Release: 1%{?dist}
Summary: A loud, live analog-style synth for the FM-1, made for the egg punk band DØGS. 32 patches in four chapters, a drive, BBD delay, spring and tape chain, a kill switch, tape stop and hold, and a street dog whose bark is your live waveform.
License: GPL-3.0
URL: https://github.com/vincentzsk-prod/dog5
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dg5-0.5.1.fwsc

%description
A loud, live analog-style synth for the FM-1, made for the egg punk band DØGS. 32 patches in four chapters, a drive, BBD delay, spring and tape chain, a kill switch, tape stop and hold, and a street dog whose bark is your live waveform.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.1-1
- update to Wed Dec 30 2026-1