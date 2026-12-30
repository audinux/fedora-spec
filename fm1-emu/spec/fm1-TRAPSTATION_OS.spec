# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TRAPSTATION_OS.webp

Name: fm1-TRAPSTATION_OS
Version: 1.1.0.3
Release: 1%{?dist}
Summary: A trap and phonk groovebox: six tracks with 808s, FM keys, bells and pads, generators for drums, hats, chords and bass, a sampler with slices, a piano roll, a live performance page with mutes, effect throws and bar jumps, and tape, VHS and vinyl colour on the master.
License: GPL-3.0
URL: https://github.com/sog-maker/trapstation-os/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/trapstationos-1.1.0.3.fwsc

%description
A trap and phonk groovebox: six tracks with 808s, FM keys, bells and pads, generators for drums, hats, chords and bass, a sampler with slices, a piano roll, a live performance page with mutes, effect throws and bar jumps, and tape, VHS and vinyl colour on the master.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0.3-1
- update to Wed Dec 30 2026-1