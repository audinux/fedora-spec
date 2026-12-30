# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-WT-2.webp

Name: fm1-WT-2
Version: 40
Release: 1%{?dist}
Summary: Open-source wavetable synth for the M-VAVE FM-1 with a charcoal and warm orange LCD. Hardware Screen Mirror lets the Chrome web editor and the iOS app follow the FM-1 screen. Orchid-style Chord Mode on page 76, Step Edit, SCULPT and GENERATE sequencer pages, Octatrack-style parameter locks, and…
License: GPL-3.0
URL: https://github.com/DedrichVonDorn/WT-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wt2-40.fwsc

%description
Open-source wavetable synth for the M-VAVE FM-1 with a charcoal and warm orange LCD. Hardware Screen Mirror lets the Chrome web editor and the iOS app follow the FM-1 screen. Orchid-style Chord Mode on page 76, Step Edit, SCULPT and GENERATE sequencer pages, Octatrack-style parameter locks, and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 40-1
- update to Wed Dec 30 2026-1