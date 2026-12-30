# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LSDJ_Burrito.webp

Name: fm1-LSDJ_Burrito
Version: 0.9.97
Release: 1%{?dist}
Summary: Little Sound Dj, the Game Boy tracker, on the FM-1: played from its keys and knobs, with per-channel filters, drive, lo-fi and an LFO, a shared echo, reverb and compressor, MIDI sync and colour themes. Bring your own LSDj: the project's web page adds it to this firmware on your computer.
License: GPL-3.0
URL: https://github.com/dreamsofbacon/lsdj-burrito-src
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lsdjburrito-0.9.97.fwsc

%description
Little Sound Dj, the Game Boy tracker, on the FM-1: played from its keys and knobs, with per-channel filters, drive, lo-fi and an LFO, a shared echo, reverb and compressor, MIDI sync and colour themes. Bring your own LSDj: the project's web page adds it to this firmware on your computer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.97-1
- update to Wed Dec 30 2026-1