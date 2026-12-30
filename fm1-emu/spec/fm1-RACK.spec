# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RACK.webp

Name: fm1-RACK
Version: 4.4
Release: 1.beta%{?dist}
Summary: A four-track groovebox in the style of a DAW session view: drums, bass, chords, lead, pads or strings on any track, 16 clips to launch, ten effects per track including a 3-band EQ with live spectrum, sidechain, 16 LFOs and USB audio. Beta, unofficial fan project.
License: MPL-2.0
URL: https://github.com/ryve-music/rack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rack-4.4-beta.fwsc

%description
A four-track groovebox in the style of a DAW session view: drums, bass, chords, lead, pads or strings on any track, 16 clips to launch, ten effects per track including a 3-band EQ with live spectrum, sidechain, 16 LFOs and USB audio. Beta, unofficial fan project.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 4.4-1.beta
- update to Wed Dec 30 2026-1