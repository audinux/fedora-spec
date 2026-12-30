# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-QC-33.webp

Name: fm1-QC-33
Version: 1
Release: 1.v0.1.5%{?dist}
Summary: An eight-track groovebox with chord sequencing, synth engines, drum kits, and a live sampler. Assign a sound, sample range, and effects to a step, queue patterns from the track grid, and arrange them into songs.
License: MPL-2.0
URL: https://github.com/quadracollision/qc33
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/qc33-1-v0.1.5.fwsc

%description
An eight-track groovebox with chord sequencing, synth engines, drum kits, and a live sampler. Assign a sound, sample range, and effects to a step, queue patterns from the track grid, and arrange them into songs.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1-1.v0.1.5
- update to Wed Dec 30 2026-1