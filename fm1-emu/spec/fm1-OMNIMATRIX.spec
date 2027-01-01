# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OMNIMATRIX.webp

Name: fm1-OMNIMATRIX
Version: 3.1.0
Release: 1%{?dist}
Summary: OMNIMATRIX v3.0 (FM-1_756) — Play-First 4-track Live Looper Groovebox (Felucca x KidFM workflow) for M-VAVE FM-1: instant live 27-key instrument, SELECT knob picks Track 1..4, PRESETS browses 18 patches across 6 engines + ~293 KB XIP ROM (D-50/M1 transients, Linn/SP-1200/909, 128 wavetables, 12…
License: GPL-3.0
URL: https://github.com/guilhermeprimata/omnimatrix
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/omnimatrix-3.1.0.fwsc

%description
OMNIMATRIX v3.0 (FM-1_756) — Play-First 4-track Live Looper Groovebox (Felucca x KidFM workflow) for M-VAVE FM-1: instant live 27-key instrument, SELECT knob picks Track 1..4, PRESETS browses 18 patches across 6 engines + ~293 KB XIP ROM (D-50/M1 transients, Linn/SP-1200/909, 128 wavetables, 12…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 3.1.0-1
- update to Fri Jan 01 2027-1