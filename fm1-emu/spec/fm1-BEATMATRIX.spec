# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BEATMATRIX.webp

Name: fm1-BEATMATRIX
Version: 1.1.0
Release: 1%{?dist}
Summary: BEATMATRIX (FM-1_753) — 16-style hybrid drum machine & rhythm generator for M-VAVE FM-1: 6-voice analog/FM + XIP transient drums, 16 global genres, Live/Step/Roll keyboard recording with [USER] lock + INSPIRE polish, microtiming & 1/32 rolls, 4+4 mutators, 27-key CHOP FX, Boom-Bot UI, and…
License: GPL-3.0
URL: https://github.com/guilhermeprimata/beatmatrix
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/beatmatrix-1.1.0.fwsc

%description
BEATMATRIX (FM-1_753) — 16-style hybrid drum machine & rhythm generator for M-VAVE FM-1: 6-voice analog/FM + XIP transient drums, 16 global genres, Live/Step/Roll keyboard recording with [USER] lock + INSPIRE polish, microtiming & 1/32 rolls, 4+4 mutators, 27-key CHOP FX, Boom-Bot UI, and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Fri Jan 01 2027-1