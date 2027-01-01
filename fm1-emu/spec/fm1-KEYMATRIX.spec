# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-KEYMATRIX.webp

Name: fm1-KEYMATRIX
Version: 1.0.0
Release: 1%{?dist}
Summary: KEYMATRIX (FM-1_755) — 4-voice polyphonic rhythmic chords, stabs & DX7/FM keyboard generator for M-VAVE FM-1: Rhodes EP, Wurlitzer, 90s House Piano, Dub Techno Stabs & Clavinet, 12 comping styles, Live/Step/Arp recording with INSPIRE/POLISH AI variation engine, 27-key CHOP FX, 32 Flash slots, and…
License: GPL-3.0
URL: https://github.com/guilhermeprimata/keymatrix
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/keymatrix-1.0.0.fwsc

%description
KEYMATRIX (FM-1_755) — 4-voice polyphonic rhythmic chords, stabs & DX7/FM keyboard generator for M-VAVE FM-1: Rhodes EP, Wurlitzer, 90s House Piano, Dub Techno Stabs & Clavinet, 12 comping styles, Live/Step/Arp recording with INSPIRE/POLISH AI variation engine, 27-key CHOP FX, 32 Flash slots, and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Fri Jan 01 2027-1