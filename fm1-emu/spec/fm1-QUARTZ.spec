# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-QUARTZ.webp

Name: fm1-QUARTZ
Version: 0.11
Release: 1%{?dist}
Summary: A four-track groovebox: Plaits' 24 models, a 16-pad kit, a step sequencer with p-locks and trig conditions, ten generative sources you can PRINT into steps (Game of Life, chords, Tonnetz, orbits, bytebeat, drum grooves by style, an improviser...), live transposition, punch-in effects, four…
License: GPL-3.0
URL: https://github.com/F0nski/quartz
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/quartz-0.11.fwsc

%description
A four-track groovebox: Plaits' 24 models, a 16-pad kit, a step sequencer with p-locks and trig conditions, ten generative sources you can PRINT into steps (Game of Life, chords, Tonnetz, orbits, bytebeat, drum grooves by style, an improviser...), live transposition, punch-in effects, four…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.11-1
- update to Wed Dec 30 2026-1