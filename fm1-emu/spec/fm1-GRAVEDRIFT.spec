# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-GRAVEDRIFT.webp

Name: fm1-GRAVEDRIFT
Version: 4.4
Release: 1%{?dist}
Summary: A haunted dungeon synth, made from GHOULBOX by Jason Persinger. Nola Drift adds her own voice as an instrument, old horns, an accordion, a bone flute and wine glasses, a reverb that blooms, 64 patterns in 4 banks, and a sequencer that answers your phrases and brings deleted notes back as ghosts.
License: GPL-3.0
URL: https://github.com/SammiBabe666/gravedrift
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gravedrift-4.4.fwsc

%description
A haunted dungeon synth, made from GHOULBOX by Jason Persinger. Nola Drift adds her own voice as an instrument, old horns, an accordion, a bone flute and wine glasses, a reverb that blooms, 64 patterns in 4 banks, and a sequencer that answers your phrases and brings deleted notes back as ghosts.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 29 2026 Yann Collette <ycollette.nospam@free.fr> - 4.4-1
- update to Tue Dec 29 2026-1