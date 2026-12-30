# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GABBERKIX.webp

Name: fm1-GABBERKIX
Version: 1.1.0
Release: 1%{?dist}
Summary: A hardcore kick designer: a synthesized 909 through EQ, distortion and hard clippers, with a punch and a sub layer. Throw random gabber kicks, shape every stage, keep 16 presets, resample one into a new kick, play it on the beat or from the keys, and sync to MIDI clock.
License: GPL-3.0
URL: https://github.com/ejtb76/gabberkix
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gabberkix-1.1.0.fwsc

%description
A hardcore kick designer: a synthesized 909 through EQ, distortion and hard clippers, with a punch and a sub layer. Throw random gabber kicks, shape every stage, keep 16 presets, resample one into a new kick, play it on the beat or from the keys, and sync to MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Wed Dec 30 2026-1