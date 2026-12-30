# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Monodrone.png

Name: fm1-Monodrone
Version: 1.5
Release: 1%{?dist}
Summary: A performance oriented drone instrument: four layers of held chords on twelve engines into dirt, filter, tape delay and reverb. Twelve punch effects, eight macros, sixteen preset scenes, 8 animated 1-bit environments.
License: MPL-2.0
URL: https://github.com/monoeater/FM-1_Monodrone
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/monodrone-1.5.fwsc

%description
A performance oriented drone instrument: four layers of held chords on twelve engines into dirt, filter, tape delay and reverb. Twelve punch effects, eight macros, sixteen preset scenes, 8 animated 1-bit environments.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5-1
- update to Wed Dec 30 2026-1