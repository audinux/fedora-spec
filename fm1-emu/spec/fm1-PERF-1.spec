# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PERF-1.webp

Name: fm1-PERF-1
Version: 1.1.0
Release: 1%{?dist}
Summary: A groovebox that plays itself while you steer it: 22 genres and 220 pieces that play like tracks, with builds, breakdowns and fills. Pad, bass, 303-style acid and DX7 pluck voices, 21 drum kits plus your own samples, an auto-DJ, effects on the keys, chords from a MIDI keyboard and a web studio…
License: GPL-3.0
URL: https://github.com/deamonSLINKY/PERF-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/perf1-1.1.0.fwsc

%description
A groovebox that plays itself while you steer it: 22 genres and 220 pieces that play like tracks, with builds, breakdowns and fills. Pad, bass, 303-style acid and DX7 pluck voices, 21 drum kits plus your own samples, an auto-DJ, effects on the keys, chords from a MIDI keyboard and a web studio…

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