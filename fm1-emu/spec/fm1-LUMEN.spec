# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LUMEN.webp

Name: fm1-LUMEN
Version: 1.0.2
Release: 1%{?dist}
Summary: Drones, minimal loops and acid: a fork of FRASIL with a lighter drum engine, acid sounds on every track, an arpeggiator on the LEAD, minimalist arpeggio modes and drum patterns, wood and tribal kits, and EVOLVE and CHAOS on every line.
License: MPL-2.0
URL: https://github.com/tronciraffaele-ops/lumen-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lumen-1.0.2.fwsc

%description
Drones, minimal loops and acid: a fork of FRASIL with a lighter drum engine, acid sounds on every track, an arpeggiator on the LEAD, minimalist arpeggio modes and drum patterns, wood and tribal kits, and EVOLVE and CHAOS on every line.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1