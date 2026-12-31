# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dark_Matter_Techno_Patterns.webp

Name: fm1-Dark_Matter_Techno_Patterns
Version: 1.1
Release: 1%{?dist}
Summary: Industrial techno patterns for the M-VAVE FM-1: acid (hold 21, decay 48, drive 9), FM steel stabs, STEELPAD, rattling percussion, rolling bassline, drone, no kick. 16 connected presets as layers opened live by filter cutoff, 135 BPM F minor. Made to pair with Dark Matter Techno Beats; MIDI clock.
License: MPL-2.0
URL: https://github.com/spmstoutjesdijk-star/dark-matter-techno-patterns
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkmattertechnopatterns-1.1.fwsc

%description
Industrial techno patterns for the M-VAVE FM-1: acid (hold 21, decay 48, drive 9), FM steel stabs, STEELPAD, rattling percussion, rolling bassline, drone, no kick. 16 connected presets as layers opened live by filter cutoff, 135 BPM F minor. Made to pair with Dark Matter Techno Beats; MIDI clock.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1-1
- update to Thu Dec 31 2026-1