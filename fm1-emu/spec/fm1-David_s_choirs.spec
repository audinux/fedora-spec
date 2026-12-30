# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-David_s_choirs.webp

Name: fm1-David_s_choirs
Version: 0.1.0
Release: 1%{?dist}
Summary: A 4-voice vocal choir synth inspired by David Li's Adult Swim Choir. Play one key for evolving SATB harmonies with backing-voice lag, or switch to 4-voice Free Poly. Shape vowels and mouth stretch with knobs and key pressure while four shaded mouths sing.
License: MIT
URL: https://github.com/crystalin/fm1choirs
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/davidschoirs-0.1.0.fwsc

%description
A 4-voice vocal choir synth inspired by David Li's Adult Swim Choir. Play one key for evolving SATB harmonies with backing-voice lag, or switch to 4-voice Free Poly. Shape vowels and mouth stretch with knobs and key pressure while four shaded mouths sing.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1
- update to Wed Dec 30 2026-1