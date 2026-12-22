# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer

Name: fm1-RMI-74
Version: 1.1
Release: 1%{?dist}
Summary: A monophonic harmonic synth inspired by 1974: two digital generators with 16 harmonics and five presets each, in crunchy 8 or 10 bit.
License: MPL-2.0
URL: https://github.com/DanielB2810/rmi74-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rmi74-1.1.fwsc

%description
A monophonic harmonic synth inspired by 1974: two digital generators with 16 harmonics and five presets each, in crunchy 8 or 10 bit.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Mon Dec 21 2026-1