# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PLATTENBAU.webp

Name: fm1-PLATTENBAU
Version: 0.1.3
Release: 1%{?dist}
Summary: A tower block at night that plays boom bap, Memphis and dark soul. Six floors are six tracks, sixteen windows are the steps: a light on is a sound. Six songs, a blank STUDIO, MIDI clock, five effects and ten save slots.
License: MPL-2.0
URL: https://github.com/sog-maker/plattenbau
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/plattenbau-0.1.3.fwsc

%description
A tower block at night that plays boom bap, Memphis and dark soul. Six floors are six tracks, sixteen windows are the steps: a light on is a sound. Six songs, a blank STUDIO, MIDI clock, five effects and ten save slots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.3-1
- update to Wed Dec 30 2026-1