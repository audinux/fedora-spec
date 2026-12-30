# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dark_Matter_Techno_Patterns.webp

Name: fm1-Dark_Matter_Techno_Patterns
Version: 0.9.2
Release: 1%{?dist}
Summary: Industrial techno patterns for the M-VAVE FM-1: acid (hold 21, decay 48, drive 9), FM stabs, STEELPAD, rattling percussion, a rolling bassline and drone, no kick. 16 connected presets at 135 BPM in F minor; follows MIDI clock.
License: MPL-2.0
URL: https://github.com/spmstoutjesdijk-star/dark-matter-techno-patterns
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkmattertechnopatterns-0.9.2.fwsc

%description
Industrial techno patterns for the M-VAVE FM-1: acid (hold 21, decay 48, drive 9), FM stabs, STEELPAD, rattling percussion, a rolling bassline and drone, no kick. 16 connected presets at 135 BPM in F minor; follows MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.2-1
- update to Wed Dec 30 2026-1