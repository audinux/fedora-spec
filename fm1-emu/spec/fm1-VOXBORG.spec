# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-VOXBORG.webp

Name: fm1-VOXBORG
Version: 0.9.1
Release: 1%{?dist}
Summary: A choir of men, women, children and robots. One key sings evolving four-part harmonies. Record a loop, pick who sings, and make the choir speak with a 16-band vocoder: your voice over USB, or a talking robot. Based on CHOIR-1 (David's choirs) by Alan Sapede.
License: MIT
URL: https://github.com/svlachos91-max/VOXBORG
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/voxborg-0.9.1.fwsc

%description
A choir of men, women, children and robots. One key sings evolving four-part harmonies. Record a loop, pick who sings, and make the choir speak with a 16-band vocoder: your voice over USB, or a talking robot. Based on CHOIR-1 (David's choirs) by Alan Sapede.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.1-1
- update to Wed Dec 30 2026-1