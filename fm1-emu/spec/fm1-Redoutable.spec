# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Redoutable.webp

Name: fm1-Redoutable
Version: 0.4.2
Release: 1%{?dist}
Summary: Redoutable is a block-based live-coding groovebox for the FM-1: 8 tracks, dynamic 12-block Strudel chain (16 types, 48 ALGO recipes), 64 voices (32 classic + 32 math formulas), 72 genre packs (12 styles x 6), 8 scenes (A-H), 16-step song arranger, 8 project save slots, stereo FX and ROM help.
License: GPL-3.0
URL: https://github.com/gtredlink/redoutable
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/redoutable-0.4.2.fwsc

%description
Redoutable is a block-based live-coding groovebox for the FM-1: 8 tracks, dynamic 12-block Strudel chain (16 types, 48 ALGO recipes), 64 voices (32 classic + 32 math formulas), 72 genre packs (12 styles x 6), 8 scenes (A-H), 16-step song arranger, 8 project save slots, stereo FX and ROM help.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.2-1
- update to Wed Dec 30 2026-1