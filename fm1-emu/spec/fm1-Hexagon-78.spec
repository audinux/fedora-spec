# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Hexagon-78.webp

Name: fm1-Hexagon-78
Version: 1.0.1
Release: 1%{?dist}
Summary: A 6-voice dual-layer Boards of Canada polysynth with 128 presets across 8 banks, 10x10 analog and haunted acoustic engines, VHS and cassette tape degradation, reverse and freeze delays, live tape motor brake, vintage media EQs, and a musical patch randomizer.
License: MPL-2.0
URL: https://github.com/Flierelier/hexagon78-fm1-boc
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hexagon78-1.0.1.fwsc

%description
A 6-voice dual-layer Boards of Canada polysynth with 128 presets across 8 banks, 10x10 analog and haunted acoustic engines, VHS and cassette tape degradation, reverse and freeze delays, live tape motor brake, vintage media EQs, and a musical patch randomizer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1