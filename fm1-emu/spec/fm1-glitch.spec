# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-glitch.webp

Name: fm1-glitch
Version: 2.0.2
Release: 1%{?dist}
Summary: GR!MM 3.0 for the M-VAVE FM-1 with a glitch lane: any step of any track can carry a glitch (stutter, reverse, tape stop, crush, chop, throw, drop) with its own chance, so the pattern glitches itself, differently every bar. GR!MM's sources, sequencer and effects, a factory bank of its own (44 new…
License: GPL-3.0
URL: https://github.com/saulofilho/glitch
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/glitch-2.0.2.fwsc

%description
GR!MM 3.0 for the M-VAVE FM-1 with a glitch lane: any step of any track can carry a glitch (stutter, reverse, tape stop, crush, chop, throw, drop) with its own chance, so the pattern glitches itself, differently every bar. GR!MM's sources, sequencer and effects, a factory bank of its own (44 new…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.2-1
- update to Wed Dec 30 2026-1